# Google 翻译 · 中英泰（旧版）

在 Alfred 使用的 Python 3 环境里安装依赖，并确保音频播放器 play 在 PATH 中可用。

```sh
python3 -m pip install google-cloud-translate google-cloud-texttospeech
brew install sox
```

在 Google Cloud 启用 Cloud Translation API 和 Cloud Text-to-Speech API。把自己的服务账号 JSON 保存在仓库外，在 Alfred 工作流环境变量 `credential_file` 中填写该文件的绝对路径。输入 `gg hello` 试译，回车复制，⌥ ↩ 朗读。输入会发送到 Google Cloud，可能产生费用。

## 历史版本截图

<img width="983" alt="Screenshot 2024-08-19 at 11 43 26" src="https://github.com/user-attachments/assets/ef2741d8-0aea-48d3-8f3c-b6ca36a1bece">

<img width="1782" alt="Screenshot 2024-08-19 at 11 59 00" src="https://github.com/user-attachments/assets/c6485c4b-fbae-4303-9d35-06a828dd826e">

<img width="975" alt="Screenshot 2024-08-19 at 11 58 24" src="https://github.com/user-attachments/assets/8e5eb3db-5821-4781-8453-9b1f5c3678d2">
