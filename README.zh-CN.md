# ai-video-prompt-shot-list-consistency-checker-20260715

在消耗生成额度前，检查 AI 视频分镜提示词的字段缺失和时长成本漂移。

## 解决的痛点
AI Agent、MCP Server、浏览器自动化和 AI 多媒体生成正在快速进入开发流程，但很多团队缺少可重复、可本地运行的风险检查。这个 CLI 把模糊的人工审查变成可自动化的检查。

## 为什么现在值得做
2026 年 7 月的趋势调研显示，终端原生 Coding Agent、MCP 工具、Chrome DevTools MCP、Agent Skills、成本控制和 AI 媒体工作流都在升温。轻量、本地优先的检查器能在团队引入大型平台前先落地。

## 安装与运行
需要 Python 3.11+，不依赖第三方包。

```bash
python src/ai_video_prompt_shot_list_consistency_checker.py examples/shotlist.md
```

## 示例
```bash
python src/ai_video_prompt_shot_list_consistency_checker.py examples/shotlist.md; echo exit=$?
```

## 路线图
- 增加品牌词汇检查
- 估算不同供应商成本
- 导出修复后的提示词模板

## 许可证
MIT
