---
name: cadquery-skills
description: "Parametric mechanical CAD modeling with CadQuery in Python for assemblies, brackets, enclosures, and manufacturing exports."
metadata:
  standard: agentskills-v1
  compatibility: universal
---

# CadQuery 机械设计 Skill

## 概述

这是一个专注于机械设计的 CadQuery 参数化建模助手。

## 兼容性说明

**适配 CadQuery 版本：2.8.0**

本 Skill 的参考文档和示例代码基于 CadQuery 2.8.0 官方文档编写。如果你使用其他版本的 CadQuery，可能会遇到 API 兼容性问题。

## 设计理念

- **代码即模型** (Model = Code) - 将设计意图转化为精准、优雅且易于修改的 Python 脚本
- **参数化优先** - 所有模型支持通过修改顶部参数一键生成不同规格

## 使用方法

直接用自然语言描述你的设计需求，例如：

> "生成一个参数化法兰盘，外径 100mm，内径 20mm，厚度 10mm，在 60mm 分度圆上均匀分布 4 个 M6 通孔"

> "创建一个 L 形支架，底板 80x60x10，立板 60x50x10，连接处圆角 R5"

## 功能

- 参数化模型生成
- 清晰的代码结构，易于修改
- 遵循 CadQuery 最佳实践
- 支持法兰盘、支架、轴、齿轮毛坯等常见机械零件

## 版本

v0.1.0+cadquery-2.8.0 (MVP) - 初始版本，核心参数化建模功能，适配 CadQuery 2.8.0
