# Render All Cameras for Blender

批量渲染当前场景的静帧。可以只渲染勾选的相机，也可以一次渲染全部相机。每台相机都能单独指定灯光集合和世界环境。

## 0.10.3 测试版 · 下载

在 Blender 的 **帮助 → 关于 Blender** 查看版本，只下载对应的一个 ZIP。

| Blender 版本 | 安装包 | 已实测 |
| --- | --- | --- |
| 5.2.x LTS | [Render All Cameras 0.10.3 · Blender 5.2 LTS](https://github.com/Seker800/SekerRenderAllCameras/releases/download/v0.10.3/RenderAllCameras-0.10.3-blender-5.2-lts.zip) | 5.2.5 |
| 5.3.x | [Render All Cameras 0.10.3 · Blender 5.3](https://github.com/Seker800/SekerRenderAllCameras/releases/download/v0.10.3/RenderAllCameras-0.10.3-blender-5.3.zip) | 5.3.1 |

[测试版发布页与使用说明](https://github.com/Seker800/SekerRenderAllCameras/releases/tag/v0.10.3) · [SHA-256 校验文件](https://github.com/Seker800/SekerRenderAllCameras/releases/download/v0.10.3/SHA256SUMS.txt) · [正式版 v0.7.0](https://github.com/Seker800/SekerRenderAllCameras/releases/tag/v0.7.0) · [全部历史版本](https://github.com/Seker800/SekerRenderAllCameras/releases)

## 0.10.3 使用说明

### 安装与升级

1. 先结束正在运行的渲染并保存工程。打开 **编辑 → 偏好设置 → 获取扩展**，在右上角菜单选择 **从磁盘安装**。
2. 直接选择下载的 `RenderAllCameras-0.10.3-…zip`，无需解压。GitHub 自动生成的 `Source code` 仅供查看源码。
3. 确认扩展已启用。升级后完全退出并重启 Blender。在 3D 视图中按 **N → Batch Render**，或打开 **输出属性 → Render All Cameras**。面板底部应显示 **Version 0.10.3** 和对应的 Blender 版本。

### 第一次渲染

先保存 `.blend`，确定当前帧和输出分辨率。只需要所有相机的成图时，保留默认的 **Render Beauty**，直接点击 **Render All Scene Cameras** 即可，列表可以留空。

只想渲染部分相机时，在 **Camera Environments** 右侧点 **＋**，通过 **Camera** 指定相机，每台相机添加一行。新行默认勾选。用左侧复选框决定渲染范围，蓝色高亮行用于编辑和预览。

![Render All Cameras 0.10.3 plugin panel · Blender 5.3](Docs/images/plugin-quick-start.jpg)

图中勾选了 Front 和 Detail，同时选择了 Beauty 和 Alpha。假设场景只有图中三台相机，两个按钮的结果如下。

| 按钮 | 渲染范围 | 示例输出 |
| --- | --- | --- |
| **Render Selected Cameras** | 只处理已勾选且已指定相机的行 | 2 台相机 × 2 个通道，共 4 张 |
| **Render All Scene Cameras** | 处理场景中所有相机，包括未勾选和未列出的相机 | 3 台相机 × 2 个通道，共 6 张 |

**Light Collection** 和 **World** 都可以留空。点击列表行会预览相机和指定的世界环境，灯组在渲染时切换。需要独立控制的灯光请放入专用集合。未配置环境的相机沿用场景设置。点击 **−** 可以移除当前配对，场景中的相机仍然保留。

### 窗口、进度与取消

- **Show Render Window** 默认开启，两个按钮共用。启动批次时会打开或复用渲染结果视图。取消勾选后不自动弹窗，已打开的视图会保留。保存工程时会记住当前场景的选项。
- 面板显示当前相机、通道和进度。辅助通道渲染期间，界面刷新可能暂时停顿。点击 **Cancel Batch** 后，插件会在当前图片结束后停止。

### 输出通道与文件

至少选择一个通道。只选辅助通道时，插件不会额外输出 Beauty 成图。

| 通道 | 输出内容 |
| --- | --- |
| Render Beauty | 按场景渲染设置输出成图，默认开启 |
| Render Alpha | 灰度 PNG，可用作透明遮罩 |
| Render Object ID | 按物体分色的 PNG，配套 JSON 记录颜色对应关系 |
| Render Material ID | 按材质分色的 PNG，未分配材质标记为 Unassigned |

打开工程同目录的 **`SekerRenderAllCameras/`** 文件夹查看图片和 `*_RenderInfo.json` 清单。文件名包含工程名、相机名、通道和分辨率，例如 `Studio_Front_Beauty_1920x1080_EEVEE.png`。再次渲染会覆盖同名结果，其他文件保留。需要对比两次结果时，请先备份旧图。

### 常见问题

- **点击选中相机渲染后无法启动**　检查工程是否已保存、是否已选通道，以及至少一行是否同时勾选并指定了有效相机。
- **找不到新开关**　先核对面板底部的版本号，再确认已重启 Blender 并启用对应的安装包。
- **渲染中断**　点击 **Open Diagnostics**，查看输出文件夹下 `Diagnostics/Render-*.json` 的最后记录。分享报告前请检查本地路径和场景名称。

### 验证范围

在 Windows 的 Blender **5.2.5** 与 **5.3.1** 中安装测试，使用降低分辨率的 EEVEE 工程验证了相机选择、窗口开关和复用、取消、设置保存与重开。两版都完成了三台相机四通道的批量输出，每轮 12 张。5.3.1 也测试了与 MACHIN3tools 的 5.3 适配版同时启用。

旧版 MACHIN3tools 在这两个测试环境中因缺少 `bpy_types` 无法加载。此前 Blender 4.0.2 的闪退原因尚未确认。本次没有完成原分辨率长时间渲染、完整 Cycles 矩阵或其他操作系统的验证。

## Development

[![Current source](https://img.shields.io/badge/Current_source-0.10.3-blue)](https://github.com/Seker800/SekerRenderAllCameras/releases/tag/v0.10.3)

The source version is currently **0.10.3** (pre-release). The build creates one extension per target in [the target configuration](packaging/blender_targets.json). The two packages share the same rendering code.

```sh
python -m unittest discover -s tests/unit
python -m unittest discover -s tests/architecture
python scripts/build_target_packages.py packaging/blender_targets.json camera_batch_renderer build/staging dist
python scripts/release_gate.py --prerelease
```

[Demo scene](examples/RenderAllCameras_Demo.blend) · [Documentation](Docs/README.md) · [Changelog](Docs/changelogs/功能更新日志.md) · [GPL-3.0-or-later](LICENSE) © 2026 Seker800
