# mdnice 排版主题说明

本项目默认使用公众号 HTML 生成器排版，mdnice CSS 是工具不可用时的降级路线。

## mdnice 降级主题

**文件**: `templates/mdnice-wechat-real-theme.css`

基于两篇真实微信公众号文章的CSS数值提取，数据来源：
- https://mp.weixin.qq.com/s/sZXl5kHA9LErEwnegpvgXg
- https://mp.weixin.qq.com/s/KWtnToEa7K-13k002K-nRw

## 核心特点

### 1. 配色方案
- **标题**: `#2563eb` (蓝色) - H2章节标题
- **正文**: `#475569` (中性灰)
- **强调**: `#2563eb` (蓝色) - 加粗文字、链接
- **次要文字**: `#64748b` (浅灰)

### 2. 字号层级
- H1/H2: 22px
- H3: 18px
- 正文: 15px

### 3. 间距系统
- H2 上方: 32px (首个H2除外)
- H2 下方: 16px
- H3 上方: 24px
- H3 下方: 12px
- 段落间距: 14px
- 列表项间距: 10px
- 行高: 1.9

### 4. 设计原则
- 极简主义，无装饰线
- 纯文字层级区分
- 蓝色用于标题和强调
- 灰色用于正文和次要内容

## 使用方法（fallback）

1. 打开 mdnice: https://editor.mdnice.com/
2. 点击右上角 **"主题"** → **"自定义"**
3. 复制 `templates/mdnice-wechat-real-theme.css` 的全部内容
4. 粘贴到自定义主题编辑器
5. 保存

## 排版流程（fallback）

1. 在 `articles/<article-slug>/upload-ready/` 中找到 `final-article.md`
2. 复制内容到 mdnice
3. 应用自定义主题
4. 导出到微信公众号

## 注意事项

- 所有尺寸和间距都经过真实文章验证
- 不要随意调整数值，除非有明确的对比测试
- 如需修改配色，只需改动颜色值，保持其他参数不变
