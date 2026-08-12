# CLI 入口

`cli.py` 是唯一命令行入口，基于 click 框架。

## 命令结构

单一命令，无子命令组：

```
vid2text <url|bvid> [-o 文件]
vid2text --version
```

- **`vid2text <url|bvid>`** — 接受完整 B站链接或纯 BV 号，执行完整流水线（下载 → 转码 → ASR → 输出）。使用 `tempfile.TemporaryDirectory()` 存放中间文件，进程退出时自动清理。
- **`vid2text <url|bvid> -o/--output 文件`** — 将转写文本写入指定文件（父目录不存在则自动创建）。此时 STDOUT 仅回显输出文件的绝对路径，便于调用方（如 Agent）再用 Read 工具读取完整内容，避免长文本经 STDOUT 返回时被从头截断。**推荐 Agent 调用时始终带上 `-o`。**
- **`vid2text --version`** — 输出版本号，不做任何处理。

## 退出码

| 退出码 | 含义 |
|--------|------|
| 0 | 成功 |
| 1 | 用户错误（无效链接、无 BV 号、缺少参数） |
| 2 | 系统错误（网络、转码、ASR 推理失败） |

错误信息输出到 STDERR。未使用 `-o` 时转写文本输出到 STDOUT；使用 `-o` 时转写文本写入文件，STDOUT 只输出文件绝对路径。
