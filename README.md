# PDF2Image

[English](./README_EN.md) | 简体中文

一个轻量级的命令行工具，用于将 PDF 文件的第一页快速转换为高质量的 PNG 图像。

## ✨ 功能特性

- 📄 **简单高效** - 仅转换 PDF 的第一页，快速处理
- 🎯 **灵活输出** - 支持自定义输出路径和文件名
- 🖼️ **高质量** - 可配置 DPI（默认 200），支持高分辨率输出
- 💻 **跨平台** - 基于 Python，支持 Windows、macOS、Linux
- 🖱️ **拖放支持** - Windows 用户可通过 BAT 文件进行图形界面操作
- ⚡ **开箱即用** - 可选的独立可执行文件版本（无需 Python 环境）

## 📋 环境要求

- **Python 3.9+**
- **PyMuPDF 1.24.0+**

## 🚀 快速开始

### 方式一：Python 脚本（推荐开发使用）

1. **安装依赖**

```bash
# 克隆仓库
git clone https://github.com/yourusername/PDF2Image.git
cd PDF2Image

# 安装依赖
python -m pip install -r requirements.txt
```

2. **基本使用**

```bash
# 最简单的用法 - 在 PDF 同目录生成 PNG
python Main.py "C:\path\to\file.pdf"

# 指定输出路径
python Main.py "C:\path\to\file.pdf" -o "C:\output\image.png"

# 自定义分辨率（DPI）
python Main.py "C:\path\to\file.pdf" --dpi 300

# 组合使用
python Main.py "C:\path\to\file.pdf" -o "C:\output\image.png" --dpi 300
```

### 方式二：拖放操作（Windows 快捷方式）

1. 确保 Python 已安装并添加到 PATH 环境变量
2. 将 PDF 文件拖放到 `convert_pdf_first_page.bat` 上
3. PNG 文件会自动生成在 PDF 的同一目录下

## 📖 详细文档

### 命令行选项

```
用法: python Main.py [-h] [-o OUTPUT] [--dpi DPI] pdf

位置参数:
  pdf              输入 PDF 文件路径

可选参数:
  -h, --help       显示帮助信息
  -o, --output     输出 PNG 文件路径（默认：与 PDF 同名，扩展名为 .png）
  --dpi DPI        输出图像的 DPI 分辨率（默认：200）
```

### 使用示例

```bash
# 示例 1：基本转换
python Main.py "document.pdf"
# 输出: document.png

# 示例 2：高分辨率（300 DPI）
python Main.py "document.pdf" --dpi 300

# 示例 3：自定义输出路径
python Main.py "C:\Documents\report.pdf" -o "C:\Images\report_cover.png"

# 示例 4：使用相对路径
python Main.py "./files/sample.pdf" -o "./output/sample.png"
```

## 🔧 开发

### 项目结构

```
PDF2Image/
├── Main.py              # 主程序
├── requirements.txt     # 项目依赖
├── requirements-build.txt # 构建依赖
├── PDF2Image.spec       # PyInstaller 配置
├── README.md            # 本文件
└── .gitignore           # Git 配置
```

### 代码特点

- 使用现代 Python 3.9+ 特性（类型注解、Union 等）
- 清晰的错误处理和用户反馈
- 支持路径通配符展开（`~` 用户目录）
- 完整的类型提示

### 本地开发

```bash
# 创建虚拟环境（可选但推荐）
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -r requirements.txt

# 运行程序
python Main.py "test.pdf"
```

## 🐛 常见问题

### Q: 如果 PyMuPDF 安装失败怎么办？

**A:** PyMuPDF 有预编译的二进制包。如果安装失败，可以尝试：

```bash
# 使用清华镜像加速
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PyMuPDF

# 或更新 pip
python -m pip install --upgrade pip
pip install PyMuPDF
```

### Q: 能否一次转换多个 PDF？

**A:** 当前版本仅处理单个 PDF。可以通过脚本循环调用实现：

```bash
# Windows PowerShell 示例
Get-ChildItem *.pdf | ForEach-Object { python Main.py $_.FullName }
```

### Q: DPI 越高越好吗？

**A:** DPI 影响输出质量和文件大小，建议：
- **150-200 DPI**：屏幕展示
- **300 DPI**：打印质量
- **600+ DPI**：高质量档案

### Q: 支持其他输出格式吗？

**A:** 当前仅支持 PNG。如需其他格式（JPG、TIFF 等），可以修改 `Main.py` 中的相关代码。

## 📦 独立可执行文件

项目包含 PyInstaller 配置（`PDF2Image.spec`），可以构建独立的可执行文件：

```bash
# 安装构建依赖
pip install -r requirements-build.txt

# 构建可执行文件
pyinstaller PDF2Image.spec

# 构建完成后在 dist/ 目录中找到 PDF2Image.exe
```

## 📝 许可证

[MIT License](LICENSE)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## ⭐ 相关资源

- [PyMuPDF 文档](https://pymupdf.readthedocs.io/)
- [Python 官方文档](https://docs.python.org/3/)

---

**如有问题或建议，欢迎在 GitHub Issues 中提出！**

