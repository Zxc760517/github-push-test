# github-push-test

用于验证本机 Git 环境与 GitHub 账号对接的测试仓库。

## 环境

| 组件 | 版本 |
|---|---|
| Git | 2.56.1.windows.1 |
| Node.js | v24.22.3 (LTS Krypton) |
| npm | 11.19.1 |
| ffmpeg | n8.1.3-20260921 |

## 用途

- 验证 `git commit` 作者归属是否被 GitHub 正确识别
- 验证 HTTPS + Git Credential Manager 推送链路
- 验证中文文件名与中文提交信息不乱码

## 运行

```bash
python check_env.py
```
