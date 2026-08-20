# try___hello_world

一个"比较完整"的 Python Hello World 示例项目，用于练习 GitHub 上传流程与项目结构组织。

## 功能

- 命令行问候程序：`python hello.py [名字]`
- 支持 `--repeat` 重复次数、`--log-level` 日志级别
- 完整单元测试（标准库 unittest，零第三方依赖）
- 标准项目结构（README / 测试 / .gitignore / requirements）

## 快速开始

```bash
# 基本用法
python hello.py World
# 重复 3 次
python hello.py --repeat 3 World
# 查看帮助
python hello.py --help
```

## 运行测试

```bash
python -m unittest test_hello -v
```

## 项目结构

```
try___hello_world/
├── hello.py          # 主程序(CLI)
├── test_hello.py     # 单元测试
├── README.md
├── requirements.txt  # 依赖声明(空, 纯标准库)
└── .gitignore
```
