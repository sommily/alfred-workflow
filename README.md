# Alfred 工作流 · 中英泰翻译与出口 IP 查询

在 macOS 上用 `gg` 翻译中文、英文和泰文，用 `ip` 查看不同线路的出口 IP 和归属地。

| 工作流 | Alfred 输入示例 | 安装包 |
| --- | --- | --- |
| [AI HUB 翻译](AIHubTranslate/) | `gg apple` → 苹果、แอปเปิ้ล | [下载 AIHubTranslate](https://github.com/sommily/alfred-workflow/raw/refs/heads/main/AIHubTranslate.alfredworkflow) |
| [IP111 查询](IP111/) | `ip` → 国内、国外、谷歌三条线路 | [下载 IP111](https://github.com/sommily/alfred-workflow/raw/refs/heads/main/IP111.alfredworkflow) |
| [Google 翻译（旧版）](GoogleTranslate/) | `gg 早上好` → 英文、泰文 | [下载 GoogleTranslate](https://github.com/sommily/alfred-workflow/raw/refs/heads/main/GoogleTranslate.alfredworkflow) |

## 安装

使用 Alfred 5 和 Powerpack。下载所需的 `.alfredworkflow` 文件，双击导入。两个翻译工作流共用 `gg`，请只启用其中一个。IP111 可以独立使用。

AI HUB 和 IP111 使用 `/usr/bin/python3`，无需安装第三方 Python 包。若终端执行 `/usr/bin/python3 --version` 提示缺少开发者工具，可运行 `xcode-select --install`。

## 用 AI HUB 翻译

在 Alfred Preferences → Workflows 选择 **AI HUB 翻译 · 中英泰**，点击 **Configure Workflow**。

| 配置项 | 填写方式 |
| --- | --- |
| API 地址 | 填写兼容 OpenAI Chat Completions 的 HTTPS Base URL，例如 `https://example.com/v1`。请替换为实际地址，保留版本路径。 |
| 模型 ID | 从服务商复制完整模型 ID，选择支持中英泰翻译和 JSON 输出的模型。 |
| API Key | 只粘贴密钥，不加 `Bearer` 或引号。 |

保存后输入 `gg 早上好`。看到英文和泰文后，用 ↑ ↓ 选择译文，按 ↩ 复制，按 ⌥ ↩ 使用 macOS 语音朗读。遇到 401、404 或 429 时，参阅[配置与排错](AIHubTranslate/README.md)。

**隐私与费用**　API Key 以明文保存在 Alfred 偏好设置中，可能随设置同步。输入停顿时会向所配置的 API 发送文本，可能产生多次计费请求。请勿分享含密钥的截图或个人配置。

## 用 IP111 查看出口 IP

输入 `ip`，无需添加参数。用 ↑ ↓ 选择线路，按 ↩ 只复制 IP 地址。某条线路超时或失败时，其他结果仍可用。

工作流并行请求 [ip111.cn](https://ip111.cn/) 及其嵌入的两个页面。国内测试使用主站，国外测试使用 `us.ip111.cn`，谷歌测试使用第三方 `sspanel.net`。三个站点都能看到对应的出口 IP。归属地由站点提供，浏览器的独立代理设置可能导致结果不同。

## Google 翻译旧版

旧版调用 Google Cloud Translation 和 Text-to-Speech，需要自行配置服务账号及依赖。详见[安装说明与历史截图](GoogleTranslate/README.md)。

> 旧版历史安装包曾包含服务账号凭证。请只使用当前版本，并使用自己的凭证。仓库维护者应在 Google Cloud 中撤销旧密钥。

## 从源码打包

进入相应的工作流目录，确保 `info.plist` 位于压缩包根目录。下面的命令只打包运行所需文件，避免带入本地设置。

```sh
(cd AIHubTranslate && zip ../AIHubTranslate.alfredworkflow info.plist icon.png main.py speech.py setup.py README.md)
(cd IP111 && zip ../IP111.alfredworkflow info.plist icon.png ip.py README.md)
(cd GoogleTranslate && zip ../GoogleTranslate.alfredworkflow info.plist icon.png main.py speech.py README.md)
```
