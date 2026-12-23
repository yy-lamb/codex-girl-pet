# Codex 娘桌宠 / Codex Girl Pet

<p align="center">
  <img src="previews/blink.gif" alt="Codex Girl blinking" width="192">
</p>

适用于 Codex 和 ChatGPT Dot 的动态像素桌宠，支持 9 类动画及 16 个环视方向。 / A pixel-art companion for Codex and ChatGPT Dot, with 9 animation states and 16 gaze directions.

## 动画示例 / Animation Examples

| 跳跃 / Jump | 环视 / Look Around | 工作 / Working |
| :---: | :---: | :---: |
| <img src="previews/jump.gif" width="192" alt="Jump"> | <img src="previews/look-around.gif" width="192" alt="Look around"> | <img src="previews/working.gif" width="192" alt="Working"> |

## 安装 / Installation

1. 安装 Python 3.11 或以上版本，下载并解压本仓库。 / Install Python 3.11 or later and download this repository.
2. 在项目目录打开终端，执行以下命令。 / Open a terminal in the project folder and run:

   ```bash
   python -m pip install -r requirements.txt
   python build.py
   ```

3. 将生成的 `build/codex-girl-pet` 文件夹复制到 `%USERPROFILE%\.codex\pets\`。 / Copy the generated folder to the Codex pets directory.
4. 重启 Codex 或刷新宠物列表，选择 **Codex Girl**。 / Restart Codex or refresh the pet picker and select **Codex Girl**.

也可将 `spritesheet.png` 导入支持 v2 图集的 ChatGPT 自定义宠物界面，用作 Dot 形象。 / Alternatively, import `spritesheet.png` into a v2-compatible ChatGPT custom pet picker for your Dot.

## 参考项目 / Credits

- [Robincheein / Blue-Fat-Fish-Table-Fridge](https://github.com/Robincheein/Blue-Fat-Fish-Table-Fridge)：原角色立绘及动作参考 / Original character artwork and animation reference.

原素材由程序从参考项目获取，供个人桌面装饰使用。 / The script retrieves the original assets from the reference project for personal desktop use.
