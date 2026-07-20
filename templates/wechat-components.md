# 微信公众号排版组件库

本组件库定义本账号的视觉风格和排版组件。生成 HTML 时必须从本文件取组件代码，不要凭记忆手写。

---

## 设计变量

| 变量 | 色值 | 用途 |
|------|------|------|
| 主色 | `#3C5A78` | 加粗、下划线、关键标记 |
| 浅底 | `#F5F5F4` | 引用块、提示块背景 |
| 深字 | `#1C1917` | 标题 |
| 正文色 | `#374151` | 正文段落 |
| 次要文字 | `#6b7280` | 说明、注释 |
| 分割线 | `#E7E5E4` | 分隔线 |
| 代码块背景 | `#1e1e1e` | 深色代码块背景 |
| 代码块文字 | `#d4d4d4` | 代码块文字 |

---

## 基础组件

### 1. 章节标题（h2）

```html
<h2 style="font-size:20px;font-weight:600;color:#1C1917;margin:32px 0 16px;line-height:1.4;">
  <span leaf="">01 章节标题</span>
</h2>
```

**使用规则**：
- 对应 Markdown `## 标题`
- 章节自动编号：01/02/03…
- 末章若为结语/总结，用 `∞` 代替数字

---

### 2. 子章节标题（h3）

```html
<h3 style="font-size:18px;font-weight:600;color:#1C1917;margin:24px 0 12px;line-height:1.4;">
  <span leaf="">子章节标题</span>
</h3>
```

**使用规则**：
- 对应 Markdown `### 标题`
- 不编号

---

### 3. 正文段落

```html
<p style="font-size:16px;color:#374151;line-height:1.8;margin:16px 0;">
  <span leaf="">正文内容。</span>
</p>
```

**使用规则**：
- 对应 Markdown 普通段落
- 中文全角标点
- 每段自动标 1-3 个关键词下划线（见组件 5）

---

### 4. 加粗（主色）

```html
<strong style="color:#3C5A78;font-weight:600;">
  <span leaf="">重点内容</span>
</strong>
```

**使用规则**：
- 对应 Markdown `**文字**`
- 用主色突出，不用黑色加粗

**嵌套示例**：
```html
<p style="font-size:16px;color:#374151;line-height:1.8;margin:16px 0;">
  <span leaf="">这是正文，</span>
  <strong style="color:#3C5A78;font-weight:600;">
    <span leaf="">这是重点</span>
  </strong>
  <span leaf="">，继续正文。</span>
</p>
```

---

### 5. 下划线标记（关键词）

```html
<span style="border-bottom:2px solid #3C5A78;padding-bottom:2px;">
  <span leaf="">关键词</span>
</span>
```

**使用规则**：
- 对应 Markdown `==高亮==` 或 `<u>文字</u>`
- **AI 自动识别**：每个正文段落主动标 1-3 个关键短语
- 优先标核心观点、结论、关键数据、专有名词
- 短语 4-15 字
- 整段无要点可不标

**嵌套示例**：
```html
<p style="...">
  <span leaf="">AI 模型的</span>
  <span style="border-bottom:2px solid #3C5A78;padding-bottom:2px;">
    <span leaf="">泛化能力</span>
  </span>
  <span leaf="">是评估的关键指标。</span>
</p>
```

---

### 6. 引用块

```html
<section style="background:#F5F5F4;border-left:4px solid #3C5A78;padding:16px;margin:16px 0;border-radius:4px;">
  <p style="font-size:15px;color:#374151;line-height:1.8;margin:0;">
    <span leaf="">引用内容。</span>
  </p>
</section>
```

**使用规则**：
- 对应 Markdown `> 引用`
- 浅绿底 + 左竖条
- 适合金句、重要结论、他人观点

---

### 7. 代码块（深色）

```html
<section style="background:#1e1e1e;color:#d4d4d4;padding:16px;border-radius:8px;margin:16px 0;font-family:Consolas,Monaco,'Courier New',monospace;font-size:14px;line-height:1.6;overflow-x:auto;">
  <p style="margin:0;"><span leaf="">def example():</span></p>
  <p style="margin:0;"><span leaf="">　　return "Hello"</span></p>
</section>
```

**使用规则**：
- 对应 Markdown ` ``` 代码块 ``` `
- 每行一个 `<p style="margin:0">`
- 缩进用全角空格 `　`（不是 HTML 源码缩进）
- **禁止** `white-space:pre`（会渲染源码缩进为大空白）

**多行示例**：
```html
<section style="background:#1e1e1e;color:#d4d4d4;padding:16px;border-radius:8px;margin:16px 0;font-family:Consolas,Monaco,'Courier New',monospace;font-size:14px;line-height:1.6;">
  <p style="margin:0;"><span leaf="">import anthropic</span></p>
  <p style="margin:0;"><span leaf=""></span></p>
  <p style="margin:0;"><span leaf="">client = anthropic.Anthropic()</span></p>
  <p style="margin:0;"><span leaf="">response = client.messages.create(</span></p>
  <p style="margin:0;"><span leaf="">　　model="claude-opus-4",</span></p>
  <p style="margin:0;"><span leaf="">　　max_tokens=1024,</span></p>
  <p style="margin:0;"><span leaf="">　　messages=[{"role":"user","content":"Hello"}]</span></p>
  <p style="margin:0;"><span leaf="">)</span></p>
</section>
```

---

### 8. 行内代码

```html
<code style="background:#f3f4f6;color:#1f2937;padding:2px 6px;border-radius:4px;font-family:Consolas,Monaco,'Courier New',monospace;font-size:14px;">
  <span leaf="">code</span>
</code>
```

**使用规则**：
- 对应 Markdown `` `code` ``
- 浅灰底 + 等宽字体

**嵌套示例**：
```html
<p style="...">
  <span leaf="">使用 </span>
  <code style="background:#f3f4f6;color:#1f2937;padding:2px 6px;border-radius:4px;font-family:Consolas,Monaco,'Courier New',monospace;font-size:14px;">
    <span leaf="">client.messages.create()</span>
  </code>
  <span leaf="">方法调用 API。</span>
</p>
```

---

### 9. 图片

```html
<section style="margin:24px 0;text-align:center;">
  <img src="图片URL" style="max-width:100%;height:auto;display:block;margin:0 auto;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,0.1);">
</section>
```

**使用规则**：
- 对应 Markdown `![说明](url)`
- `max-width:100%` 保持原尺寸，大图自适应
- 居中对齐
- 轻微圆角和阴影

**带说明的图片**：
```html
<section style="margin:24px 0;text-align:center;">
  <img src="图片URL" style="max-width:100%;height:auto;display:block;margin:0 auto;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,0.1);">
  <p style="font-size:14px;color:#6b7280;margin:8px 0 0;line-height:1.6;">
    <span leaf="">图片说明文字</span>
  </p>
</section>
```

**规则**：只有 `![说明](url)` 里真有说明文字才加说明段落，`![](url)` 空 alt 不要编造。

---

### 10. 分割线

```html
<section style="margin:24px 0;text-align:center;">
  <span style="display:inline-block;width:40px;height:1px;background:#E7E5E4;"></span>
</section>
```

**使用规则**：
- 对应 Markdown `---` 或 `***`
- 居中短线，不用通栏 `<hr>`

---

### 11. 无序列表

```html
<section style="margin:16px 0;">
  <p style="font-size:16px;color:#374151;line-height:1.8;margin:8px 0;">
    <span style="color:#3C5A78;font-weight:600;" leaf="">•　</span>
    <span leaf="">列表项内容。</span>
  </p>
  <p style="font-size:16px;color:#374151;line-height:1.8;margin:8px 0;">
    <span style="color:#3C5A78;font-weight:600;" leaf="">•　</span>
    <span leaf="">第二项内容。</span>
  </p>
</section>
```

**使用规则**：
- 对应 Markdown `- 项` 或 `* 项`
- 主色圆点（行内 span，后跟全角空格；禁用 position:absolute——平台会过滤定位属性，2026-07-09 修正）
- 每项一个 `<p>`

---

### 12. 有序列表

```html
<section style="margin:16px 0;">
  <p style="font-size:16px;color:#374151;line-height:1.8;margin:8px 0;">
    <span style="color:#3C5A78;font-weight:600;" leaf="">1.　</span>
    <span leaf="">第一步操作说明。</span>
  </p>
  <p style="font-size:16px;color:#374151;line-height:1.8;margin:8px 0;">
    <span style="color:#3C5A78;font-weight:600;" leaf="">2.　</span>
    <span leaf="">第二步操作说明。</span>
  </p>
</section>
```

**使用规则**：
- 对应 Markdown `1. 项`
- 主色数字编号（行内 span，后跟全角空格；禁用 position:absolute——平台会过滤定位属性，2026-07-09 修正）
- 每项一个 `<p>`

---

### 13. 提示块（注意/重要）

```html
<section style="background:#fff7ed;border-left:4px solid #f97316;padding:16px;margin:16px 0;border-radius:4px;">
  <p style="font-size:15px;color:#9a3412;font-weight:600;margin:0 0 8px;">
    <span leaf="">⚠️ 注意</span>
  </p>
  <p style="font-size:15px;color:#374151;line-height:1.8;margin:0;">
    <span leaf="">这里是需要特别注意的内容。</span>
  </p>
</section>
```

**使用规则**：
- 手动插入（Markdown 无对应语法）
- 用于警告、注意事项、重要提示

---

### 14. 作者签名 + CTA 模块（固定格式）

```html
<section style="border-top:1px solid #E7E5E4;margin:32px 0 0;padding:24px 0 0;">
  <p style="font-size:15px;color:#6b7280;line-height:1.8;margin:8px 0;">
    <span leaf="">[你的固定签名]</span>
  </p>
  <p style="font-size:15px;color:#374151;line-height:1.8;margin:8px 0;">
    <span leaf="">如果这篇文章对你有启发，</span>
    <strong style="color:#3C5A78;font-weight:600;">
      <span leaf="">点个【赞】和【在看】</span>
    </strong>
    <span leaf="">，让更多人看到。</span>
  </p>
  <p style="font-size:15px;color:#6b7280;line-height:1.8;margin:8px 0;">
    <span leaf="">评论区聊聊：{{具体问题}}</span>
  </p>
</section>
```

**使用规则**：
- 固定放在文章末尾，有且仅有一处
- `{{具体问题}}` 替换为本文相关的开放式问题
- 签名文案固定不变
- 如果原文末尾已有作者签名段落，直接沿用原文，不替换

**问题示例**：
- "你用 AI 遇到过「能跑但不专业」的情况吗？"
- "你会试试这个方法吗？说说你的场景"
- "你觉得 X 和 Y 哪个更适合你的场景？"

---

## 组合规则

### Markdown 映射表

| Markdown | 组件编号 | 说明 |
|----------|---------|------|
| `# 标题` | — | 不渲染（公众号单独设置） |
| `## 标题` | 1 | 章节标题（h2），自动编号 |
| `### 标题` | 2 | 子章节标题（h3），不编号 |
| 普通段落 | 3 | 正文段落，自动标关键词 |
| `**加粗**` | 4 | 主色加粗 |
| `==高亮==` 或 `<u>文字</u>` | 5 | 下划线标记 |
| `> 引用` | 6 | 引用块 |
| ` ``` 代码 ``` ` | 7 | 代码块（深色） |
| `` `code` `` | 8 | 行内代码 |
| `![说明](url)` | 9 | 图片（带说明） |
| `![](url)` | 9 | 图片（无说明） |
| `---` 或 `***` | 10 | 分割线 |
| `- 项` 或 `* 项` | 11 | 无序列表 |
| `1. 项` | 12 | 有序列表 |
| （手动） | 13 | 提示块 |
| （手动） | 14 | 作者签名 + CTA |

---

### 文章结构模板

```html
<section style="max-width:750px;margin:0 auto;padding:20px;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;">
  
  <!-- 章节 1 -->
  <h2 style="..."><span leaf="">01 章节标题</span></h2>
  <p style="..."><span leaf="">正文段落。</span></p>
  <p style="..."><span leaf="">第二段。</span></p>
  
  <!-- 章节 2 -->
  <h2 style="..."><span leaf="">02 第二章</span></h2>
  <p style="..."><span leaf="">正文。</span></p>
  
  <!-- 代码示例 -->
  <section style="...">
    <p style="margin:0;"><span leaf="">代码行</span></p>
  </section>
  
  <!-- 图片 -->
  <section style="...">
    <img src="..." style="...">
  </section>
  
  <!-- 末章（结语） -->
  <h2 style="..."><span leaf="">∞ 结语</span></h2>
  <p style="..."><span leaf="">总结内容。</span></p>
  
  <!-- 作者签名 + CTA（固定末尾） -->
  <section style="border-top:1px solid #E7E5E4;margin:32px 0 0;padding:24px 0 0;">
    <p style="..."><span leaf="">[你的固定签名]</span></p>
    <p style="..."><span leaf="">如果这篇文章对你有启发，</span><strong style="..."><span leaf="">点个【赞】和【在看】</span></strong><span leaf="">，让更多人看到。</span></p>
    <p style="..."><span leaf="">评论区聊聊：你会试试这个方法吗？</span></p>
  </section>
  
</section>
```

---

## 使用注意事项

### 1. 关键词下划线（重要特色）

每个正文段落（组件 3）AI 自动识别并标记 1-3 个关键短语：

```html
<p style="font-size:16px;color:#374151;line-height:1.8;margin:16px 0;">
  <span leaf="">AI 模型的</span>
  <span style="border-bottom:2px solid #3C5A78;padding-bottom:2px;">
    <span leaf="">上下文窗口</span>
  </span>
  <span leaf="">决定了它能处理的</span>
  <span style="border-bottom:2px solid #3C5A78;padding-bottom:2px;">
    <span leaf="">最大输入长度</span>
  </span>
  <span leaf="">。</span>
</p>
```

**识别规则**：
- 核心观点、结论、关键数据优先
- 短语 4-15 字
- 整段无要点可不标
- 不要标过于密集（一段 1-3 个）

---

### 2. 章节编号规则

```
01 第一章
02 第二章
03 第三章
∞ 结语      ← 末章用 ∞ 代替数字（如果是结语/总结类）
```

末章判断标准：标题包含"结语""总结""结尾""最后"等词。

---

### 3. 代码块避坑

**错误**（会产生大空白，反例勿抄——用 text 围栏避免 lint 误报）：
```text
<section style="white-space:pre;">
  代码
</section>
```

**正确**：
```html
<section style="...">
  <p style="margin:0;"><span leaf="">代码第一行</span></p>
  <p style="margin:0;"><span leaf="">代码第二行</span></p>
</section>
```

---

### 4. 图片说明规则

```
![AI 模型架构图](url)  → 生成说明
![](url)               → 不生成说明
```

不要编造说明，只用 Markdown 里实际提供的。

---

### 5. 作者签名规则

- 固定放在文章末尾
- 有且仅有一处
- 如果原文末尾已有"我是XXX"或"点赞在看"类段落，识别并合并到这个组件，不要重复生成

---

## 校验规则

生成 HTML 后必须通过校验：

```bash
python scripts/gzh-tools/validate_gzh_html.py <生成的HTML>
```

**交付标准**：
- ERROR 清零
- 半角标点 WARN 清零

**组件库自身每次变更后必须跑源头检查**（2026-07-09 起。当天实战曾发现库内列表组件带平台禁用的 `position:absolute`，是库和校验器互相矛盾了很久没人发现）：

```bash
python scripts/gzh-tools/component_lint.py templates/wechat-components.md
```

反例/错误示范代码块一律用 ```text 围栏（不用 ```html），避免被 lint 当作组件误报。

常见 ERROR：
- 文字节点漏 `<span leaf="">` 包裹
- 使用了禁用标签/属性
- 代码块用了 `white-space:pre`

---

## 参考资料

- 平台约束：`docs/gongzhonghao/wechat-platform-constraints.md`
- 生成指令：`docs/gongzhonghao/wechat-html-generation.md`
- 校验脚本：`scripts/gzh-tools/validate_gzh_html.py`

---

### 15. 表格

```html
<section style="margin:24px 0;overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;font-size:15px;">
    <thead>
      <tr style="background:#F5F5F4;">
        <th style="padding:12px;text-align:left;border:1px solid #E7E5E4;font-weight:600;color:#1C1917;">
          <span leaf="">表头 1</span>
        </th>
        <th style="padding:12px;text-align:left;border:1px solid #E7E5E4;font-weight:600;color:#1C1917;">
          <span leaf="">表头 2</span>
        </th>
        <th style="padding:12px;text-align:left;border:1px solid #E7E5E4;font-weight:600;color:#1C1917;">
          <span leaf="">表头 3</span>
        </th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 1</span>
        </td>
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 2</span>
        </td>
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 3</span>
        </td>
      </tr>
      <tr style="background:#FAFAF9;">
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 4</span>
        </td>
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 5</span>
        </td>
        <td style="padding:12px;border:1px solid #E7E5E4;color:#374151;">
          <span leaf="">数据 6</span>
        </td>
      </tr>
    </tbody>
  </table>
</section>
```

**使用规则**：
- 对应 Markdown 表格 `| 列 |`
- 表头浅底（`#F5F5F4`）
- 奇偶行交替背景（偶数行 `#FAFAF9`）
- 所有单元格文字用 `<span leaf="">` 包裹
- `overflow-x:auto` 支持横向滚动（窄屏）

---

### 16. 流程图（横向步骤）

```html
<section style="margin:24px 0;padding:20px;background:#F5F5F4;border-radius:8px;">
  <section style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;">
    
    <section style="flex:1;min-width:120px;text-align:center;margin:8px;">
      <section style="background:#3C5A78;color:#ffffff;padding:12px 16px;border-radius:6px;font-weight:600;">
        <span leaf="">步骤 1</span>
      </section>
      <p style="font-size:14px;color:#6b7280;margin:8px 0 0;line-height:1.6;">
        <span leaf="">简短说明</span>
      </p>
    </section>
    
    <section style="flex:0 0 auto;color:#3C5A78;font-size:20px;margin:0 8px;">
      <span leaf="">→</span>
    </section>
    
    <section style="flex:1;min-width:120px;text-align:center;margin:8px;">
      <section style="background:#3C5A78;color:#ffffff;padding:12px 16px;border-radius:6px;font-weight:600;">
        <span leaf="">步骤 2</span>
      </section>
      <p style="font-size:14px;color:#6b7280;margin:8px 0 0;line-height:1.6;">
        <span leaf="">简短说明</span>
      </p>
    </section>
    
    <section style="flex:0 0 auto;color:#3C5A78;font-size:20px;margin:0 8px;">
      <span leaf="">→</span>
    </section>
    
    <section style="flex:1;min-width:120px;text-align:center;margin:8px;">
      <section style="background:#3C5A78;color:#ffffff;padding:12px 16px;border-radius:6px;font-weight:600;">
        <span leaf="">步骤 3</span>
      </section>
      <p style="font-size:14px;color:#6b7280;margin:8px 0 0;line-height:1.6;">
        <span leaf="">简短说明</span>
      </p>
    </section>
    
  </section>
</section>
```

**使用规则**：
- 横向流程，箭头连接
- 主色块 + 白字（步骤标题）
- 下方灰字说明
- `flex-wrap:wrap` 窄屏自动换行
- 适合 3-5 个步骤

---

### 17. 并列卡片（对比/特性展示）

```html
<section style="display:flex;gap:16px;margin:24px 0;flex-wrap:wrap;">
  
  <!-- 卡片 1 -->
  <section style="flex:1;min-width:200px;background:#F5F5F4;padding:20px;border-radius:8px;border-left:4px solid #3C5A78;">
    <h4 style="font-size:17px;font-weight:600;color:#1C1917;margin:0 0 12px;line-height:1.4;">
      <span leaf="">特性 A</span>
    </h4>
    <p style="font-size:15px;color:#374151;line-height:1.7;margin:0;">
      <span leaf="">这里是特性 A 的详细说明，可以包含多行文字。</span>
    </p>
  </section>
  
  <!-- 卡片 2 -->
  <section style="flex:1;min-width:200px;background:#F5F5F4;padding:20px;border-radius:8px;border-left:4px solid #3C5A78;">
    <h4 style="font-size:17px;font-weight:600;color:#1C1917;margin:0 0 12px;line-height:1.4;">
      <span leaf="">特性 B</span>
    </h4>
    <p style="font-size:15px;color:#374151;line-height:1.7;margin:0;">
      <span leaf="">这里是特性 B 的详细说明，可以包含多行文字。</span>
    </p>
  </section>
  
  <!-- 卡片 3 -->
  <section style="flex:1;min-width:200px;background:#F5F5F4;padding:20px;border-radius:8px;border-left:4px solid #3C5A78;">
    <h4 style="font-size:17px;font-weight:600;color:#1C1917;margin:0 0 12px;line-height:1.4;">
      <span leaf="">特性 C</span>
    </h4>
    <p style="font-size:15px;color:#374151;line-height:1.7;margin:0;">
      <span leaf="">这里是特性 C 的详细说明，可以包含多行文字。</span>
    </p>
  </section>
  
</section>
```

**使用规则**：
- 横向并列，等宽卡片
- 左侧主色竖条
- 浅底 + 圆角
- `flex-wrap:wrap` 窄屏自动堆叠
- 适合 2-4 个并列项（对比、特性、优劣势）

**对比型变体**（✓/✗ 标记）：
```html
<section style="display:flex;gap:16px;margin:24px 0;flex-wrap:wrap;">
  
  <!-- 优势卡片 -->
  <section style="flex:1;min-width:200px;background:#F5F5F4;padding:20px;border-radius:8px;border-left:4px solid #3C5A78;">
    <p style="font-size:16px;color:#3C5A78;margin:0 0 8px;font-weight:600;">
      <span leaf="">✓ 优势</span>
    </p>
    <p style="font-size:15px;color:#374151;line-height:1.7;margin:0;">
      <span leaf="">这里列举优势内容。</span>
    </p>
  </section>
  
  <!-- 劣势卡片 -->
  <section style="flex:1;min-width:200px;background:#F5F5F4;padding:20px;border-radius:8px;border-left:4px solid #dc2626;">
    <p style="font-size:16px;color:#dc2626;margin:0 0 8px;font-weight:600;">
      <span leaf="">✗ 劣势</span>
    </p>
    <p style="font-size:15px;color:#374151;line-height:1.7;margin:0;">
      <span leaf="">这里列举劣势内容。</span>
    </p>
  </section>
  
</section>
```

---

## 新增组件使用说明

### Markdown 映射表（新增）

| Markdown | 组件编号 | 说明 |
|----------|---------|------|
| `\| 表头 \|` | 15 | 表格（奇偶行交替） |
| （手动） | 16 | 流程图（横向步骤） |
| （手动） | 17 | 并列卡片（对比/特性） |

### 使用场景

**表格（组件 15）**：
- 数据对比（价格、参数、性能）
- 配置清单
- 时间线事件
- 版本对比

**流程图（组件 16）**：
- 操作步骤（3-5 步）
- 流程说明
- 发展阶段
- 决策路径

**并列卡片（组件 17）**：
- 产品对比（A vs B）
- 特性列表（3 个核心特性）
- 优劣势对比（✓ vs ✗）
- 方案选择

