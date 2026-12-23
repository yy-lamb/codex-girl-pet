# Codex Girl Pet · Codex 娘桌宠

<p align="center">
  <img src="previews/blink.gif" alt="Codex Girl blinking" width="192">
</p>

一个适用于 Codex 和 ChatGPT Dot 的动态桌宠。支持眨眼、思考、工作、等待、开心、睡眠等 9 类动画，以及 16 个环视方向。

## 动画示例 / Animation examples

| 跳跃 / Jump | 环视 / Look around |
| :---: | :---: |
| <img src="previews/jump.gif" width="192" alt="Jump"> | <img src="previews/look-around.gif" width="192" alt="Look around"> |

## 安装

1. 安装 Python 3.11 或以上版本，下载并解压本仓库。
2. 在项目目录打开终端，执行：

   ```bash
   python -m pip install -r requirements.txt
   python build.py
   ```

3. 将生成的 `build/codex-girl-pet` 文件夹复制到 `%USERPROFILE%\.codex\pets\`。
4. 重启 Codex 或刷新宠物列表，选择 **Codex Girl**。也可将生成的 `spritesheet.png` 导入支持 v2 图集的 ChatGPT 自定义宠物界面，用作 Dot 的形象。

## 参考项目

- [Robincheein / Blue-Fat-Fish-Table-Fridge](https://github.com/Robincheein/Blue-Fat-Fish-Table-Fridge)：原角色立绘及动作参考。

本仓库提供生成代码和三个效果演示，原素材由程序从参考项目获取，供个人桌面装饰使用。

---

# English

An animated Codex Girl companion for Codex and ChatGPT Dot, with nine animation states including blinking, thinking, working, waiting, celebrating and sleeping, plus 16 gaze directions.

## Installation

1. Install Python 3.11 or later and download this repository.
2. Open a terminal in the project folder and run:

   ```bash
   python -m pip install -r requirements.txt
   python build.py
   ```

3. Copy the generated `build/codex-girl-pet` folder to `%USERPROFILE%\.codex\pets\`.
4. Restart Codex or refresh the pet picker and select **Codex Girl**. You can also import the generated `spritesheet.png` into a v2-compatible ChatGPT custom pet picker for your Dot.

## Credits

- [Robincheein / Blue-Fat-Fish-Table-Fridge](https://github.com/Robincheein/Blue-Fat-Fish-Table-Fridge): original character artwork and animation reference.

This repository contains the generation code and three demonstration GIFs. The script retrieves the original assets from the reference project for personal desktop use.
