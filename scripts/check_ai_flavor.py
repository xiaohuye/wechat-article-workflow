#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI味道检测工具 - 强制质量监控
用于公众号文章写作的质量把关

规则规范：docs/gongzhonghao/ai-flavor-patterns.md
（改词表先改文档，再同步本脚本；A 类 FAIL 阻断，B 类 WARN 人工裁决）

检测结果带 id/count 机器字段，供 final_score.py 复用。

Usage:
    python check_ai_flavor.py --setup          # 初始化检测工具
    python check_ai_flavor.py <file>           # 检测单个文件
    python check_ai_flavor.py <file> --strict  # 严格模式（用于section检测）
"""

import sys
import re
from pathlib import Path

# 设置UTF-8输出
sys.stdout.reconfigure(encoding='utf-8')

# ---------- 词表与规则（规范：docs/gongzhonghao/ai-flavor-patterns.md） ----------

# A1 硬禁词：出现即 FAIL
HARD_BAN_PATTERNS = [
    # 原有 11 词中的 9 个字面词（两条结构式移入 A4）
    "值得注意的是", "需要指出的是", "不难发现", "显而易见", "毋庸置疑",
    "综上所述", "总而言之", "换句话说", "不言而喻",
    # 2026-07-09 自 Humanizer-zh 引入
    "值得一提的是", "不得不说",
    "彰显", "划时代", "不断演变", r"注入了?新的?活力", "新篇章",
    "令人叹为观止", "坐落于", "充满活力", "蓬勃发展", "保驾护航", "织锦",
    "深入探讨", "赋能", "潜在地",
    "拭目以待", "未来可期",
    # 2026-08-05 自 human-writing 引入：硬停词 + 黑话
    "说白了", "说穿了", "先说结论",
    "抓手", "拉通", "认知跃迁", "降本增效", "全链路", "组合拳",
    "顶层设计", "技术底座", "商业闭环", "价值闭环", "能力沉淀", "价值释放",
    "能力建设", "打开想象空间", "结构性机会", "关键命题", "深层逻辑",
    "公共底座", "技术主权", "单点风险", "主脊柱", "材料锚点", "认知增量",
    "迭代闭环",
]

# A2 限频词：超过阈值 FAIL {词: 全文上限}
LIMITED_PHRASES = {
    "此外": 2, "至关重要": 1, "凸显": 1, "致力于": 1,
    "毫无疑问": 1, "众所周知": 1, "事实上": 2, "本质上": 2,
    "某种程度上": 1, "无缝": 1, "里程碑": 1,
    "颠覆性": 1, "革命性": 1, "重磅": 1,
}

# A3 模糊归因：出现即 FAIL（溯源到具体来源，或删除）
VAGUE_ATTRIBUTION_PATTERNS = [
    r"专家们?(?:认为|指出|表示|警告)",
    r"业内人士", r"分析人士",
    r"观察(?:者|人士)(?:认为|指出|表示)",
    r"有(?:专家|分析|观点|声音)(?:认为|指出|称)",
    r"行业报告显示", r"多方消息", r"据悉",
]

# A4 结构式套话：出现即 FAIL
STRUCTURE_PATTERNS = [
    (r"首先[，,][\s\S]{0,150}?其次[，,]", "首先，…其次，…（模板分点）"),
    (r"一方面[，,]?[\s\S]{0,150}?另一方面", "一方面…另一方面"),
]

# A5 句尾肤浅分析：逗号后接"体现了/反映了…"式收尾从句，全文 ≤2
ING_ANALYSIS_PATTERN = (
    r"[，,][^。！？\n]{0,30}?"
    r"(?:体现|反映|折射|印证|昭示|见证|凸显)(?:了|出|着)"
    r"[^。！？\n]{0,40}[。！？]"
)
ING_ANALYSIS_MAX = 2

# B 类：系动词回避/夸大意义句式，≤2 提示
SIGNIFICANCE_PATTERN = (
    r"标志着|见证了"
    r"|(?:扮演|充当)着?[^。！？\n]{0,12}(?:角色|作用)"
    r"|作为[^。！？，\n]{2,15}的(?:证明|象征|标志|体现)"
)

# B 类：虚假范围"从X到Y"（排除数字/字母，避免误伤日期版本区间），≤2 提示
FAKE_RANGE_PATTERN = r"从[^。！？，、；\n0-9a-zA-Z]{2,10}到[^。！？，、；\n0-9a-zA-Z]{2,10}"

# B 类：否定式排比等重复句式 [(正则, 名称, 上限)]
# 阈值经两篇已发布文章校准（2026-07-09），见 ai-flavor-patterns.md B 类
# 2026-08-05：「不是…而是」4→2，human-writing 动作级翻案腔裁决，标题与金句豁免
REPETITIVE_PATTERNS = [
    (r"不仅仅是", "不仅仅是…句式", 1),
    (r"不是[^。！？，\n]{1,20}，?而是", "不是…而是…句式", 2),
    (r"不仅[^。！？\n]{1,30}而且", "不仅…而且…句式", 3),
    (r"既[^。！？，\n]{1,15}又", "既…又…句式", 3),
    (r"这是[^。！？\n]{2,25}的", "这是…的…句式", 5),
]

# B 类：翻案腔变形（2026-08-05 自 human-writing）——WARN，逐处人工裁决
PIVOT_VARIANT_PATTERNS = [
    (r"(?:总|一直|曾|都)?以为[^！？\n]{2,60}?(?:其实|才发现|才明白|才知道|后来才)", "以为体"),
    (r"回头(?:看|一看)?才(?:发现|明白|知道)", "回头才发现"),
    (r"[^，。！？\n]{1,12}不重要，(?:重要|要紧)的是", "抬价体"),
    (r"真正[^，。！？\n]{0,16}的(?:，)?是", "真正…的是"),
    (r"答案(?:是否定的|恰恰相反)|恰恰相反", "恰恰相反"),
    (r"与其说[^。！？\n]{0,90}(?:不如|毋宁|倒不如)", "与其说…不如说"),
    (r"看似[^。！？\n]{0,90}(?:其实|实际|实则)", "看似…实则"),
    (r"表面(?:上)?[^。！？\n]{0,90}(?:其实|实际|实则)", "表面…实际"),
]

# B 类：名词化句式（2026-08-05 自 human-writing）——还原成直接动词
NOMINALIZATION_PATTERNS = [
    (r"进行(?:了|一次|一场|着)?[^。，！？\n]{0,10}(?:调整|优化|升级|分析|讨论|沟通|梳理|复盘|迭代|探索|尝试|思考|规划|布局)", "进行了X"),
    (r"实现了?[^。，！？\n]{0,14}的?[^。，！？\n]{0,6}(?:提升|增长|突破|转变|跃升|落地)", "实现了…提升"),
    (r"完成了?对[^。，！？\n]{0,16}的", "完成了对…"),
    (r"起到了?[^。，！？\n]{0,12}的?作用", "起到了…作用"),
    (r"具有[^。，！？\n]{0,10}(?:意义|价值)", "具有…意义"),
]

# B 类：连词密度（2026-08-05 自 human-writing），每千字上限 7
CONJUNCTIONS = (
    "因为", "所以", "但是", "然而", "同时", "此外", "而且", "并且", "因此", "不仅",
)
CONJUNCTION_DENSITY_MAX = 7

# B 类：句长变异系数下限（2026-08-05 自 human-writing），至少 12 句才统计
SENTENCE_CV_MIN = 0.42

# B 类：借喻领域（2026-08-05 自 human-writing），800 字内 ≥3 套报警
METAPHOR_FIELDS = {
    "温度": ("降温", "升温", "冷却", "余温"),
    "生死战争": ("杀死", "死因", "枪响", "开火", "战场", "引爆", "弹药"),
    "建筑灾害": ("坍塌", "崩塌", "地基", "砖头", "支柱", "废墟"),
    "仓储租赁": ("仓库", "库房", "租金", "取货", "入库", "库存"),
    "道路竞赛": ("赛道", "跑道", "岔路", "十字路口", "终点线", "门票"),
    "机器器官": ("齿轮", "引擎", "发动机", "血管", "骨架", "肌肉"),
    "海洋航行": ("蓝海", "浪潮", "潮水", "航船", "灯塔", "彼岸"),
}

# B 类：段落开头高频词（2026-08-05 自 human-writing），单词 ≥4 次报警
REPEATED_OPENERS = (
    "其实", "不过", "当然", "所以", "但是", "后来", "当时",
    "很多人", "问题是", "更重要的是", "说到这里",
)

# B 类：语境黑话（2026-08-05 自 human-writing）——本义准确保留，抬价时改写
CONTEXT_JARGON = (
    "底层逻辑", "沉淀", "颗粒度", "对齐", "协同", "链路", "生态位",
    "心智", "范式", "方法论", "核心变量", "打法", "想象空间", "闭环",
)

# B 类：模型偏爱的抒情词（2026-08-05 自 human-writing revision.md），≥2 处报警
LYRIC_WORDS = (
    "安放", "抵达", "微光", "褶皱", "丰盈", "滚烫",
    "轻盈", "赤裸", "剥开", "锋利", "坚硬", "柔软",
)

# B 类：内联标题列表（- **标题：** 内容 / - **标题**：内容）
INLINE_HEADER_PATTERN = r"^\s*[-*+]\s+\*\*[^*\n]{1,40}(?:[：:]\s*\*\*|\*\*[：:])"

# B 类：emoji
EMOJI_PATTERN = r"[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]"

BOLD_MAX = 20


class AIFlavorChecker:
    """AI味道检测器"""

    def __init__(self, strict_mode=False):
        self.strict_mode = strict_mode

    # ---------- 引用豁免 ----------

    @staticmethod
    def _strip_exempt(text):
        """剥离不算作者痕迹的内容：代码块、blockquote、直接引语、链接URL"""
        text = re.sub(r"```[\s\S]*?```", "◇", text)
        text = re.sub(r"`[^`\n]+`", "◇", text)
        text = re.sub(r"^\s*>.*$", "◇", text, flags=re.M)  # 含设计金句
        text = re.sub(r"「[^」\n]{1,120}」", "「◇」", text)
        text = re.sub(r"『[^』\n]{1,120}』", "『◇』", text)
        text = re.sub(r"“[^”\n]{1,120}”", "“◇”", text)
        text = re.sub(r"\]\([^)\n]+\)", "](◇)", text)
        return text

    @staticmethod
    def _contexts(text, pattern, limit=3, span=16):
        out = []
        for m in re.finditer(pattern, text):
            s = max(0, m.start() - span)
            ctx = text[s:m.end() + span].replace("\n", " ")
            out.append(f"…{ctx}…")
            if len(out) >= limit:
                break
        return out

    # ---------- 主入口 ----------

    def check_file(self, filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            raw = f.read()
        text = self._strip_exempt(raw)

        checks = [
            self._check_dashes(text),
            self._check_long_sentences(text),
            self._check_hard_ban(text),
            self._check_limited(text),
            self._check_vague_attribution(text),
            self._check_structures(text),
            self._check_ing_analysis(text),
            self._check_parentheses(text),
            self._check_significance(text),
            self._check_fake_range(text),
            self._check_rhythm(text),
            self._check_repetitive(text),
            self._check_bold(text),
            self._check_inline_headers(text),
            self._check_emoji(text),
            # 2026-08-05 自 human-writing 引入
            self._check_pivot_variants(text),
            self._check_nominalization(text),
            self._check_conjunction_density(text),
            self._check_sentence_cv(text),
            self._check_heavy_de(text),
            self._check_metaphor_cluster(text),
            self._check_opener_repeat(text),
            self._check_bracket_quotes(raw),
            self._check_context_jargon(text),
            self._check_anaphora(text),
            self._check_lyric_words(text),
        ]
        return checks

    # ---------- A 类：FAIL ----------

    def _check_dashes(self, text):
        count = len(re.findall(r"——", text))
        return {
            "id": "dashes", "name": "破折号", "level": "FAIL",
            "pass": count == 0, "count": count,
            "summary": f"{count} 处（目标 0）",
            "details": self._contexts(text, r"——") if count else [],
        }

    def _check_long_sentences(self, text):
        sentences = [s.strip() for s in re.split(r"[。！？\n]+", text)]
        longs = [s for s in sentences if len(s) > 40]
        details = [f"[{len(s)}字] {s[:60]}…" if len(s) > 60 else f"[{len(s)}字] {s}"
                   for s in longs[:5]]
        return {
            "id": "long_sentences", "name": "长句(>40字)", "level": "FAIL",
            "pass": len(longs) <= 25, "count": len(longs),
            "summary": f"{len(longs)} 个（目标 ≤25）",
            "details": details if len(longs) > 25 else [],
        }

    def _check_hard_ban(self, text):
        found = []
        for pat in HARD_BAN_PATTERNS:
            n = len(re.findall(pat, text))
            if n:
                found.append((pat, n))
        details = []
        for pat, n in found:
            details.append(f"「{pat}」×{n}")
            details.extend("  " + c for c in self._contexts(text, pat, limit=2))
        return {
            "id": "hard_ban", "name": "硬禁词(A1)", "level": "FAIL",
            "pass": not found, "count": len(found),
            "summary": f"{len(found)} 个词命中（目标 0）",
            "details": details,
        }

    def _check_limited(self, text):
        over = []
        for word, cap in LIMITED_PHRASES.items():
            n = len(re.findall(word, text))
            if n > cap:
                over.append(f"「{word}」×{n}（上限 {cap}）")
        return {
            "id": "limited", "name": "限频词(A2)", "level": "FAIL",
            "pass": not over, "count": len(over),
            "summary": f"{len(over)} 个词超限" if over else "全部达标",
            "details": over,
        }

    def _check_vague_attribution(self, text):
        details = []
        total = 0
        for pat in VAGUE_ATTRIBUTION_PATTERNS:
            n = len(re.findall(pat, text))
            if n:
                total += n
                details.extend(self._contexts(text, pat, limit=2))
        return {
            "id": "vague", "name": "模糊归因(A3)", "level": "FAIL",
            "pass": total == 0, "count": total,
            "summary": f"{total} 处（目标 0，溯源或删除）",
            "details": details,
        }

    def _check_structures(self, text):
        details = []
        for pat, name in STRUCTURE_PATTERNS:
            n = len(re.findall(pat, text))
            if n:
                details.append(f"{name} ×{n}")
        return {
            "id": "structures", "name": "结构式套话(A4)", "level": "FAIL",
            "pass": not details, "count": len(details),
            "summary": f"{len(details)} 种命中（目标 0）",
            "details": details,
        }

    def _check_ing_analysis(self, text):
        count = len(re.findall(ING_ANALYSIS_PATTERN, text))
        return {
            "id": "ing", "name": "句尾肤浅分析(A5)", "level": "FAIL",
            "pass": count <= ING_ANALYSIS_MAX, "count": count,
            "summary": f"{count} 处（目标 ≤{ING_ANALYSIS_MAX}）",
            "details": self._contexts(text, ING_ANALYSIS_PATTERN, limit=5)
                       if count > ING_ANALYSIS_MAX else [],
        }

    def _check_parentheses(self, text):
        count = len(re.findall(r"（[^）]+）", text))
        return {
            "id": "parens", "name": "括号补充", "level": "FAIL",
            "pass": count <= 15, "count": count,
            "summary": f"{count} 处（目标 ≤15）",
            "details": [],
        }

    # ---------- B 类：WARN（人工裁决，不阻断） ----------

    def _check_significance(self, text):
        count = len(re.findall(SIGNIFICANCE_PATTERN, text))
        return {
            "id": "significance", "name": "系动词回避/夸大句式", "level": "WARN",
            "pass": count <= 2, "count": count,
            "summary": f"{count} 处（建议 ≤2）",
            "details": self._contexts(text, SIGNIFICANCE_PATTERN, limit=4)
                       if count > 2 else [],
        }

    def _check_fake_range(self, text):
        count = len(re.findall(FAKE_RANGE_PATTERN, text))
        return {
            "id": "fake_range", "name": "虚假范围(从X到Y)", "level": "WARN",
            "pass": count <= 2, "count": count,
            "summary": f"{count} 处（建议 ≤2）",
            "details": self._contexts(text, FAKE_RANGE_PATTERN, limit=4)
                       if count > 2 else [],
        }

    def _check_rhythm(self, text):
        # 只查正文行：列表/表格/标题的等长是正常结构，不计
        prose_lines = [ln for ln in text.split("\n")
                       if not re.match(r"^\s*(?:[-*+]\s|\d+[.、]\s*|\||#)", ln)]
        sentences = [s.strip() for s in re.split(r"[。！？\n]+", "\n".join(prose_lines))
                     if len(s.strip()) >= 15]
        runs = []
        i = 0
        while i < len(sentences) - 2:
            lens = [len(sentences[i]), len(sentences[i + 1]), len(sentences[i + 2])]
            if max(lens) - min(lens) <= 5:
                runs.append(sentences[i][:20] + "…")
                i += 3
            else:
                i += 1
        return {
            "id": "rhythm", "name": "节奏单调(连续3句等长)", "level": "WARN",
            "pass": len(runs) < 3, "count": len(runs),
            "summary": f"{len(runs)} 处（建议 <3，列表行不计）",
            "details": [f"起于：{r}" for r in runs[:3]] if len(runs) >= 3 else [],
        }

    def _check_repetitive(self, text):
        over = []
        for pat, name, cap in REPETITIVE_PATTERNS:
            n = len(re.findall(pat, text))
            if n > cap:
                over.append(f"{name} ×{n}（建议 ≤{cap}）")
        return {
            "id": "repetitive", "name": "否定式排比/重复句式", "level": "WARN",
            "pass": not over, "count": len(over),
            "summary": f"{len(over)} 种超限" if over else "达标",
            "details": over,
        }

    def _check_bold(self, text):
        count = len(re.findall(r"\*\*[^*\n]+\*\*", text))
        return {
            "id": "bold", "name": "加粗滥用", "level": "WARN",
            "pass": count <= BOLD_MAX, "count": count,
            "summary": f"{count} 处（建议 ≤{BOLD_MAX}，设计金句在引用块内不计）",
            "details": [],
        }

    def _check_inline_headers(self, text):
        count = len(re.findall(INLINE_HEADER_PATTERN, text, flags=re.M))
        return {
            "id": "inline_headers", "name": "内联标题列表", "level": "WARN",
            "pass": count == 0, "count": count,
            "summary": f"{count} 处（- **标题：** 式列表，建议改为行文）",
            "details": [],
        }

    def _check_emoji(self, text):
        count = len(re.findall(EMOJI_PATTERN, text))
        return {
            "id": "emoji", "name": "emoji", "level": "WARN",
            "pass": count == 0, "count": count,
            "summary": f"{count} 处（正文建议 0，排版阶段另议）",
            "details": [],
        }

    # ---------- B 类新增（2026-08-05 自 human-writing） ----------

    @staticmethod
    def _han(text):
        return len(re.findall(r"[一-鿿]", text))

    def _check_pivot_variants(self, text):
        hits = []
        for pat, name in PIVOT_VARIANT_PATTERNS:
            n = len(re.findall(pat, text))
            if n:
                hits.append(f"{name} ×{n}")
        return {
            "id": "pivot_variants", "name": "翻案腔变形(human-writing)", "level": "WARN",
            "pass": not hits, "count": len(hits),
            "summary": f"{len(hits)} 种命中（逐处人工裁决，见 ai-flavor-patterns.md 裁决 6）"
                       if hits else "达标",
            "details": hits,
        }

    def _check_nominalization(self, text):
        details = []
        total = 0
        for pat, name in NOMINALIZATION_PATTERNS:
            n = len(re.findall(pat, text))
            if n:
                total += n
                details.append(f"{name} ×{n}")
        return {
            "id": "nominalization", "name": "名词化句式(human-writing)", "level": "WARN",
            "pass": total == 0, "count": total,
            "summary": f"{total} 处（还原成直接动词：进行了调整→改了）",
            "details": details,
        }

    def _check_conjunction_density(self, text):
        total_han = self._han(text)
        if total_han < 600:
            return {
                "id": "conj_density", "name": "连词密度(human-writing)", "level": "WARN",
                "pass": True, "count": 0,
                "summary": "全文不足 600 字，不计", "details": [],
            }
        count = sum(len(re.findall(re.escape(w), text)) for w in CONJUNCTIONS)
        density = count * 1000 / total_han
        return {
            "id": "conj_density", "name": "连词密度(human-writing)", "level": "WARN",
            "pass": density <= CONJUNCTION_DENSITY_MAX, "count": count,
            "summary": f"{count} 个 / 每千字 {density:.1f}（建议 ≤{CONJUNCTION_DENSITY_MAX}，删掉一半试试）",
            "details": [],
        }

    def _check_sentence_cv(self, text):
        prose_lines = [ln for ln in text.split("\n")
                       if not re.match(r"^\s*(?:[-*+]\s|\d+[.、]\s*|\||#)", ln)]
        sentences = [s for s in re.split(r"[。！？\n]+", "\n".join(prose_lines))
                     if self._han(s) >= 4]
        if len(sentences) < 12:
            return {
                "id": "sentence_cv", "name": "句长变异系数(human-writing)", "level": "WARN",
                "pass": True, "count": len(sentences),
                "summary": f"仅 {len(sentences)} 句，样本不足不计", "details": [],
            }
        lengths = [self._han(s) for s in sentences]
        mean = sum(lengths) / len(lengths)
        variance = sum((v - mean) ** 2 for v in lengths) / len(lengths)
        cv = (variance ** 0.5) / mean if mean else 0
        return {
            "id": "sentence_cv", "name": "句长变异系数(human-writing)", "level": "WARN",
            "pass": cv >= SENTENCE_CV_MIN, "count": len(sentences),
            "summary": f"{cv:.2f}（建议 ≥{SENTENCE_CV_MIN}；放开几句让它长过 30 字，压短几句到 10 字内）",
            "details": [],
        }

    def _check_heavy_de(self, text):
        sentences = re.split(r"[。！？\n]+", text)
        heavy = [s.strip() for s in sentences
                 if self._han(s) >= 38 and s.count("的") >= 4]
        cap = max(1, self._han(text) // 1500)
        return {
            "id": "heavy_de", "name": "重定语句(human-writing)", "level": "WARN",
            "pass": len(heavy) <= cap, "count": len(heavy),
            "summary": f"{len(heavy)} 个 ≥38 字且 4 个以上「的」的长句（建议 ≤{cap}，把做事的人和动作提前）",
            "details": [f"[{self._han(s)}字] {s[:50]}…" for s in heavy[:3]]
                       if len(heavy) > cap else [],
        }

    def _check_metaphor_cluster(self, text):
        hits = []
        for field, words in METAPHOR_FIELDS.items():
            for word in words:
                for m in re.finditer(re.escape(word), text):
                    hits.append((m.start(), field, word))
        hits.sort()
        cluster = None
        for i, (start, _, _) in enumerate(hits):
            window = [h for h in hits[i:] if h[0] - start <= 800]
            fields = {h[1] for h in window}
            if len(fields) >= 3:
                cluster = (window, fields)
                break
        if not cluster:
            return {
                "id": "metaphor_cluster", "name": "借喻混场(human-writing)", "level": "WARN",
                "pass": True, "count": 0, "summary": "无 800 字内 3 套借喻", "details": [],
            }
        window, fields = cluster
        samples = sorted({h[2] for h in window})[:6]
        return {
            "id": "metaphor_cluster", "name": "借喻混场(human-writing)", "level": "WARN",
            "pass": False, "count": len(fields),
            "summary": f"800 字内混用 {len(fields)} 套借喻（{'、'.join(sorted(fields))}），先还原本义",
            "details": ["例词：" + "、".join(samples)],
        }

    def _check_opener_repeat(self, text):
        counts = {}
        for block in re.split(r"\n\s*\n", text):
            clean = block.strip().lstrip(">").strip()
            if not clean or re.match(r"^(?:[-*+]\s|\d+[.、]\s*|#|http|```|\|)", clean):
                continue
            for opener in REPEATED_OPENERS:
                if clean.startswith(opener):
                    counts[opener] = counts.get(opener, 0) + 1
                    break
        over = [f"「{w}」段首 ×{n}" for w, n in sorted(counts.items()) if n >= 4]
        return {
            "id": "opener_repeat", "name": "段落开头重复(human-writing)", "level": "WARN",
            "pass": not over, "count": len(over),
            "summary": f"{len(over)} 个词重复作段首" if over else "达标",
            "details": over,
        }

    def _check_bracket_quotes(self, raw):
        # 对原文计数（_strip_exempt 会掏空「」内容），只剔除代码块与 blockquote
        text = re.sub(r"```[\s\S]*?```", "", raw)
        text = re.sub(r"^\s*>.*$", "", text, flags=re.M)
        count = len(re.findall(r"「[^」\n]{1,6}」", text))
        cap = max(4, self._han(text) // 300)
        return {
            "id": "bracket_quotes", "name": "「」短语密度(human-writing)", "level": "WARN",
            "pass": count <= cap, "count": count,
            "summary": f"{count} 处短短语（建议 ≤{cap}，太密像在批量造金句）",
            "details": [],
        }

    def _check_context_jargon(self, text):
        # 与 A1 硬禁词重叠的位置不计（如"商业闭环"里的"闭环"）
        hard_spans = []
        for pat in HARD_BAN_PATTERNS:
            hard_spans.extend(m.span() for m in re.finditer(pat, text))
        found = []
        for word in CONTEXT_JARGON:
            n = 0
            for m in re.finditer(re.escape(word), text):
                if any(m.start() < e and m.end() > s for s, e in hard_spans):
                    continue
                n += 1
            if n:
                found.append(f"「{word}」×{n}")
        return {
            "id": "context_jargon", "name": "语境黑话(human-writing)", "level": "WARN",
            "pass": not found, "count": len(found),
            "summary": f"{len(found)} 个词需结合语境判断（本义准确保留，抬价时改写）"
                       if found else "达标",
            "details": found,
        }

    def _check_anaphora(self, text):
        # 同一句里三个以上小句用同一个两字开头 = 同构排比，留两项
        hits = []
        for sentence in re.split(r"[。！？\n]+", text):
            clauses = [c.strip() for c in re.split(r"[，、；,;]", sentence)
                       if self._han(c) >= 3]
            if len(clauses) < 3:
                continue
            run = 1
            for prev, cur in zip(clauses, clauses[1:]):
                if prev[:2] == cur[:2] and re.match(r"[一-鿿]{2}", cur):
                    run += 1
                    if run >= 3:
                        hits.append(sentence[:44] + "…")
                        break
                else:
                    run = 1
        return {
            "id": "anaphora", "name": "同构排比(human-writing)", "level": "WARN",
            "pass": not hits, "count": len(hits),
            "summary": f"{len(hits)} 处三连以上同构排比（留两项，第三项换说法或删）"
                       if hits else "达标",
            "details": hits[:3],
        }

    def _check_lyric_words(self, text):
        found = [w for w in LYRIC_WORDS if re.search(re.escape(w), text)]
        return {
            "id": "lyric_words", "name": "抒情词(human-writing)", "level": "WARN",
            "pass": len(found) < 2, "count": len(found),
            "summary": f"{len(found)} 个模型偏爱抒情词（写具体事物保留，给抽象概念穿衣服时删）",
            "details": ["、".join(found)] if len(found) >= 2 else [],
        }

    # ---------- 报告 ----------

    def print_report(self, checks, filepath):
        print("=" * 60)
        print(f"AI 味道检测报告 - {Path(filepath).name}")
        print(f"规则: docs/gongzhonghao/ai-flavor-patterns.md")
        print("=" * 60)

        fails = [c for c in checks if c["level"] == "FAIL"]
        warns = [c for c in checks if c["level"] == "WARN"]
        failed = [c for c in fails if not c["pass"]]
        warned = [c for c in warns if not c["pass"]]

        print("\n[A 类硬卡]")
        for c in fails:
            mark = "✅" if c["pass"] else "❌"
            print(f"{mark} {c['name']}: {c['summary']}")
            if not c["pass"]:
                for d in c["details"]:
                    print(f"     {d}")

        print("\n[B 类提示（人工裁决，不阻断）]")
        if warned:
            for c in warned:
                print(f"⚠️  {c['name']}: {c['summary']}")
                for d in c["details"]:
                    print(f"     {d}")
        else:
            print("✅ 无提示")

        print("\n" + "=" * 60)
        if failed:
            names = ", ".join(c["name"] for c in failed)
            print(f"❌ 检测未通过 - {len(failed)} 类硬卡问题: {names}")
            if self.strict_mode:
                print("⚠️  严格模式：请立即修复后再继续写作")
            return False
        suffix = f"（{len(warned)} 条提示待人工裁决）" if warned else ""
        print(f"✅ 硬卡全部通过{suffix}")
        return True


def setup():
    """初始化检测工具"""
    print("=" * 60)
    print("质量检测工具初始化")
    print("=" * 60)
    print("\n✅ 检测工具已就绪")
    print("\n量化目标（A 类硬卡）:")
    print("  - 破折号: 0处")
    print("  - 长句(>40字): ≤25个")
    print("  - 硬禁词/结构式套话/模糊归因: 0处")
    print("  - 限频词: 不超各自阈值")
    print("  - 句尾肤浅分析: ≤2处")
    print("  - 括号补充: ≤15处")
    print("  - 硬停词(说白了/说穿了/先说结论)与黑话(human-writing清单): 0处")
    print("\nB 类新增提示（2026-08-05 自 human-writing，人工裁决）:")
    print("  - 翻案腔变形 / 名词化句式 / 连词密度 / 句长变异系数")
    print("  - 重定语句 / 借喻混场 / 段落开头重复 / 「」短语密度 / 语境黑话")
    print("\n开始写作前，请确保已读取:")
    print("  1. docs/gongzhonghao/style-guide.md")
    print("  2. docs/gongzhonghao/benchmark-style-analysis.md")
    print("  3. docs/gongzhonghao/quality-gates.md")
    print("  4. docs/gongzhonghao/ai-flavor-patterns.md")


def main():
    if len(sys.argv) < 2:
        print("用法: python check_ai_flavor.py <file> [--strict]")
        print("      python check_ai_flavor.py --setup")
        sys.exit(1)

    if sys.argv[1] == "--setup":
        setup()
        sys.exit(0)

    filepath = sys.argv[1]
    strict_mode = "--strict" in sys.argv

    if not Path(filepath).exists():
        print(f"❌ 文件不存在: {filepath}")
        sys.exit(1)

    checker = AIFlavorChecker(strict_mode=strict_mode)
    checks = checker.check_file(filepath)
    passed = checker.print_report(checks, filepath)

    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
