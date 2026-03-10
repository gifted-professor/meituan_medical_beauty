# 美团医美数据可视化系统

> **项目性质：** 本科毕业设计
> **系统全称：** 基于 Flask 的美团医美数据可视化分析系统
> **运行地址：** http://localhost:5001
> **开发时间：** 2026 年

---

## 目录

- [一、项目概述](#一项目概述)
- [二、相关技术介绍](#二相关技术介绍)
- [三、需求分析](#三需求分析)
- [四、系统设计](#四系统设计)
- [五、系统实现](#五系统实现)
- [六、系统优化](#六系统优化)
- [七、系统测试](#七系统测试)
- [八、部署说明](#八部署说明)
- [九、项目总结](#九项目总结)

---

## 一、项目概述

### 1.1 选题背景

近年来，中国医疗美容行业呈现高速增长态势。根据行业报告，中国医美市场规模已突破千亿元，且仍保持两位数的年均增长率。美团作为国内领先的生活服务电商平台，其医美板块汇聚了海量的项目信息、价格数据、用户评价和销量数据。然而，这些原始数据以 Excel 表格形式存在，数据量大、维度多，直接阅读难以快速发现规律和趋势。

数据可视化是将抽象数据转化为直观图形的有效手段。通过可视化技术，可以将复杂的医美市场数据转化为柱状图、饼图、折线图等图表，帮助用户快速理解数据分布、发现市场趋势、辅助决策分析。

### 1.2 研究目的与意义

本系统以美团平台真实医美数据为基础，设计并实现一个 B/S 架构的数据可视化分析平台，具有以下研究目的和意义：

1. **数据价值挖掘：** 将海量医美原始数据通过 ECharts 图表直观呈现，揭示品类热度、城市分布、价格带构成、门店类型等维度的市场规律
2. **多维度分析能力：** 提供按品类、按城市、按价格带三大分析视角，支持用户从不同维度探索数据
3. **系统化管理：** 构建完整的后台管理体系，包含用户管理、数据管理、留言管理等模块，实现数据的导入、查看和管理闭环
4. **工程实践：** 综合运用 Python Web 开发、数据库设计、前端可视化等技术，完成一个完整的软件工程实践

### 1.3 主要工作内容

本项目的主要工作内容包括：

- 完成系统需求分析，明确功能需求和非功能需求
- 设计系统架构，采用 B/S 架构和 MVC 分层模式
- 设计数据库，建立用户表、医美数据表和留言表
- 实现后端服务，包括用户认证、数据 API、后台管理等模块
- 实现前端界面，使用 ECharts 构建交互式数据可视化图表
- 实现 Excel 数据批量导入功能
- 完成系统优化，包括静态资源本地化、图表渲染优化、权限控制增强等
- 编写一键部署脚本，降低系统部署门槛

---

## 二、相关技术介绍

### 2.1 后端技术

#### 2.1.1 Python 3.12.9

Python 是一种高级通用编程语言，以语法简洁、生态丰富著称。本系统使用 Python 3.12.9 作为后端开发语言，主要利用其在 Web 开发和数据处理方面的优势。Python 拥有丰富的第三方库，能够高效完成数据清洗（pandas）、Web 服务（Flask）、数据库操作（SQLAlchemy）等任务。

#### 2.1.2 Flask 3.0.0

Flask 是一个基于 Python 的轻量级 Web 应用框架，由 Armin Ronacher 开发。Flask 的核心设计理念是"微框架"，只提供 Web 开发的核心功能（路由、请求处理、模板渲染），其余功能通过扩展实现。选择 Flask 的原因：

- **轻量灵活：** 不强制项目结构，适合中小型项目快速开发
- **Blueprint 机制：** 支持模块化开发，便于代码组织和团队协作
- **Jinja2 模板：** 内置强大的模板引擎，支持模板继承和宏定义
- **丰富的扩展生态：** Flask-SQLAlchemy、Flask-Login 等扩展覆盖常见需求

在本系统中，Flask 负责处理 HTTP 请求、路由分发、模板渲染和 JSON API 响应。

#### 2.1.3 Flask-SQLAlchemy 3.1.1

Flask-SQLAlchemy 是 Flask 的数据库扩展，集成了 SQLAlchemy ORM（对象关系映射）框架。它将数据库表映射为 Python 类，将 SQL 操作转化为面向对象的方法调用，降低了数据库操作的复杂度。在本系统中，Flask-SQLAlchemy 用于：

- 定义数据模型（User、MedicalBeautyData、Feedback）
- 执行数据库查询（聚合统计、分组排序、条件筛选）
- 管理数据库会话和事务

#### 2.1.4 Flask-Login 0.6.3

Flask-Login 是 Flask 的用户认证扩展，提供用户会话管理功能。它负责：

- 用户登录状态维护（基于 Session）
- `@login_required` 装饰器实现页面访问控制
- `current_user` 代理对象获取当前登录用户信息
- 用户加载回调机制（`user_loader`）

#### 2.1.5 PyMySQL 1.1.0

PyMySQL 是纯 Python 实现的 MySQL 客户端库，作为 SQLAlchemy 连接 MySQL 数据库的驱动。它通过 `mysql+pymysql://` 连接串与 MySQL 服务器通信，支持 UTF-8 编码和事务操作。

#### 2.1.6 pandas 2.1.4

pandas 是 Python 的数据分析库，提供 DataFrame 数据结构和丰富的数据操作方法。在本系统中，pandas 主要用于 Excel 数据导入流程：

- 使用 `pd.read_excel()` 读取 Excel 文件
- 使用 `rename(columns=...)` 完成中文列名到英文字段名的映射
- 使用 `fillna()` 和 `astype()` 进行数据清洗和类型转换
- 使用 `to_dict('records')` 将 DataFrame 转为字典列表，供批量入库

#### 2.1.7 openpyxl 3.1.2

openpyxl 是 Python 的 Excel 读写库，作为 pandas 读取 `.xlsx` 格式文件的后端引擎。

#### 2.1.8 Werkzeug 3.0.1

Werkzeug 是 Flask 的底层 WSGI 工具库，本系统主要使用其两项功能：

- **密码哈希：** `generate_password_hash()` 和 `check_password_hash()` 实现密码的 PBKDF2-SHA256 加密存储与校验
- **文件名安全处理：** `secure_filename()` 对上传文件名进行安全过滤，防止路径遍历攻击

### 2.2 前端技术

#### 2.2.1 Bootstrap 5.3.0

Bootstrap 是全球最流行的前端 UI 框架，由 Twitter 团队开发。本系统使用 Bootstrap 5.3.0，主要利用以下特性：

- **响应式栅格系统：** 12 列栅格布局（`col-md-6`、`col-lg-4` 等），自动适配不同屏幕尺寸
- **UI 组件库：** 卡片（Card）、表格（Table）、表单（Form）、导航栏（Navbar）、徽章（Badge）、按钮（Button）等
- **Bootstrap Icons：** 图标字体库，提供导航和操作按钮的图标

#### 2.2.2 ECharts 5.4.3

ECharts 是由百度团队开发的开源 JavaScript 可视化图表库，具有丰富的图表类型和良好的交互体验。选择 ECharts 的原因：

- **图表类型丰富：** 支持柱状图、饼图、折线图、散点图等多种图表类型
- **交互能力强：** 内置 tooltip 提示框、legend 图例、数据缩放等交互组件
- **响应式支持：** 通过 `resize()` 方法自适应容器尺寸变化
- **中文社区活跃：** 文档完善，中文支持良好

本系统中使用的图表类型包括：

| 图表类型 | 使用场景 |
|---------|---------|
| 柱状图（Bar） | 品类销量 TOP5、城市销量 TOP10、子类销量分布、子类平均价格 |
| 横向柱状图（Bar） | 城市销量排名、城市分布 TOP10 |
| 饼图 / 环形图（Pie） | 价格带分布、门店类型对比 |
| 折线面积图（Line + Area） | 评分分布、折扣率分布 |

#### 2.2.3 Jinja2 模板引擎

Jinja2 是 Flask 内置的模板引擎，支持模板继承、条件判断、循环遍历和变量插值。本系统的模板层次结构为：

```
base.html                   ← 基础模板（导航栏、Flash 消息、CSS/JS 引用）
├── auth/login.html          ← 登录页
├── auth/register.html       ← 注册页
├── user/index.html          ← 数据概览页
├── user/category.html       ← 按品类分析页
├── user/city.html           ← 按城市分析页
├── user/price.html          ← 按价格带分析页
├── user/feedback.html       ← 留言反馈页
├── admin/dashboard.html     ← 管理后台首页
├── admin/users.html         ← 用户管理页
├── admin/data.html          ← 数据管理页
├── admin/feedbacks.html     ← 留言管理页
├── admin/profile.html       ← 个人中心页
└── admin/settings.html      ← 系统设置页
```

#### 2.2.4 HTML5 / CSS3 / JavaScript

- **HTML5：** 页面结构标记，使用语义化标签
- **CSS3：** 自定义样式（`style.css`），包括卡片悬浮动画、导航高亮、响应式适配等
- **JavaScript（ES6+）：** 前端交互逻辑，包括 Fetch API 异步数据请求、DOM 操作、ECharts 图表渲染

### 2.3 数据库

#### 2.3.1 MySQL 9.2.0

MySQL 是全球最流行的开源关系型数据库管理系统，本系统使用 MySQL 9.2.0（ZIP 免安装版）作为主数据库。选择 MySQL 的原因：

- 成熟稳定，社区生态完善
- 支持复杂的聚合查询（GROUP BY、SUM、AVG、COUNT、DISTINCT）
- 支持索引优化，提升查询性能
- 字符集支持 `utf8mb4`，兼容中文和特殊字符

#### 2.3.2 SQLite（备用）

系统同时支持 SQLite 作为备用数据库，通过 `run_local_server.py` 脚本可在无 MySQL 环境下快速体验系统功能。SQLite 为单文件嵌入式数据库，无需安装数据库服务。

### 2.4 开发工具与环境

| 项目 | 说明 |
|------|------|
| 操作系统 | Windows 11 Pro |
| 编程语言 | Python 3.12.9 |
| Web 框架 | Flask 3.0.0 |
| 数据库 | MySQL 9.2.0 |
| 前端框架 | Bootstrap 5.3.0 |
| 图表库 | ECharts 5.4.3 |
| 包管理 | pip（Python 包管理器） |
| 版本管理 | Git |

---

## 三、需求分析

### 3.1 功能需求

#### 3.1.1 用户端功能

用户端面向所有注册用户（普通用户），提供数据可视化浏览和留言反馈功能。

| 功能模块 | 功能描述 |
|---------|---------|
| 数据概览 | 展示总项目数、总销量、平均评分、平均折扣率四项核心指标；显示热门品类 TOP5 柱状图、城市销量 TOP10 横向柱状图、价格带分布饼图、门店类型对比饼图 |
| 按品类分析 | 选择品类后展示该品类下子类销量分布柱状图、子类平均价格对比柱状图、评分分布折线面积图 |
| 按城市分析 | 选择城市后展示该城市品类销量分布柱状图、价格带分布环形图、门店类型对比环形图 |
| 按价格带分析 | 选择价格带后展示品类分布柱状图、城市分布 TOP10 横向柱状图、折扣率分布折线面积图 |
| 留言反馈 | 提交文字留言（支持上传截图），查看个人历史留言记录 |

#### 3.1.2 管理端功能

管理端面向系统管理员，提供数据管理和用户管理功能。

| 功能模块 | 功能描述 |
|---------|---------|
| 管理仪表盘 | 展示注册用户数、数据总量、留言总数、覆盖城市数、项目品类数五项统计指标；显示与用户端相同的四张概览图表；提供快捷操作入口和系统信息 |
| 用户管理 | 查看所有用户列表（ID、用户名、姓名、角色、状态、注册时间）；支持启用/禁用用户账号；支持切换用户角色（普通用户/管理员） |
| 数据管理 | 上传 Excel 文件批量导入医美数据；查看各城市和各品类的数据量统计；一键清空全部医美数据 |
| 留言管理 | 查看所有用户的留言列表（用户名、内容、截图、时间） |
| 个人中心 | 修改个人姓名；修改登录密码（需验证原密码） |
| 系统设置 | 首页展示图表配置；系统名称设置 |

#### 3.1.3 认证系统

| 功能 | 描述 |
|------|------|
| 用户登录 | 用户名 + 密码登录，登录后根据角色自动跳转（管理员 → 管理后台，普通用户 → 数据概览） |
| 用户注册 | 填写用户名、姓名（选填）、密码、确认密码；注册后角色默认为普通用户 |
| 退出登录 | 清除用户会话，重定向到登录页 |
| 角色分离 | 管理员和普通用户拥有不同的导航菜单和可访问页面 |

### 3.2 非功能需求

| 需求类型 | 描述 |
|---------|------|
| 响应式设计 | 基于 Bootstrap 栅格系统，适配桌面端和移动端屏幕 |
| 离线可用 | 所有静态资源（CSS、JS、字体）本地化部署，不依赖外部 CDN |
| 性能优化 | ECharts 懒初始化，避免隐藏容器下初始化导致的尺寸异常；数据导入采用 500 条批量提交 |
| 安全性 | 密码使用 PBKDF2-SHA256 哈希存储；上传文件名经 `secure_filename` 过滤；管理端接口通过 `admin_required` 装饰器保护；禁用账号下次请求即失效 |
| 可部署性 | 提供一键部署脚本（bat），支持 Windows 环境自动安装 Python、MySQL 及初始化数据库 |

### 3.3 用户角色分析

系统定义了两类用户角色：

#### 普通用户（role = 'user'）

- 可访问：数据概览、按品类分析、按城市分析、按价格带分析、留言反馈
- 不可访问：管理后台所有页面
- 导航菜单：数据概览、按品类、按城市、按价格带、留言反馈

#### 管理员（role = 'admin'）

- 可访问：所有用户端页面 + 管理后台所有页面
- 特有权限：用户启用/禁用、角色切换、数据导入/清空、留言查看、系统设置
- 导航菜单：管理首页、数据可视化（下拉菜单）、用户管理、数据管理、留言管理、系统设置
- 限制：不能禁用自己的账号、不能修改自己的角色

### 3.4 功能用例清单

| 编号 | 用例名称 | 参与者 | 前置条件 | 主要流程 |
|------|---------|--------|---------|---------|
| UC01 | 用户登录 | 所有用户 | 已注册账号 | 输入用户名密码 → 系统验证 → 跳转对应首页 |
| UC02 | 用户注册 | 访客 | 无 | 填写注册信息 → 系统创建账号 → 跳转登录页 |
| UC03 | 查看数据概览 | 已登录用户 | 已登录 | 进入首页 → 系统请求概览 API → 渲染四项指标和四张图表 |
| UC04 | 按品类分析 | 已登录用户 | 已登录 | 选择品类 → 系统请求品类 API → 渲染三张图表 |
| UC05 | 按城市分析 | 已登录用户 | 已登录 | 选择城市 → 系统请求城市 API → 渲染三张图表 |
| UC06 | 按价格带分析 | 已登录用户 | 已登录 | 选择价格带 → 系统请求价格带 API → 渲染三张图表 |
| UC07 | 提交留言 | 已登录用户 | 已登录 | 输入内容 → 可选上传图片 → 提交 → 显示成功提示 |
| UC08 | 管理用户 | 管理员 | 管理员已登录 | 查看用户列表 → 点击启用/禁用或角色切换 → AJAX 更新 |
| UC09 | 导入数据 | 管理员 | 管理员已登录 | 上传 Excel → pandas 解析 → 批量入库 → 显示导入数量 |
| UC10 | 清空数据 | 管理员 | 管理员已登录 | 点击清空 → 确认弹窗 → 删除全部数据 |
| UC11 | 查看留言 | 管理员 | 管理员已登录 | 进入留言管理 → 查看所有用户留言列表 |
| UC12 | 修改个人信息 | 管理员 | 管理员已登录 | 修改姓名或密码 → 保存 → 提示成功 |

---

## 四、系统设计

### 4.1 系统架构设计

本系统采用 **B/S（Browser/Server）架构**，用户通过浏览器访问系统，所有业务逻辑在服务器端处理。

系统内部采用 **MVC 分层架构**，通过 Flask Blueprint 机制实现模块化：

```
┌─────────────────────────────────────────────────────┐
│                    浏览器（Browser）                    │
│         HTML + CSS + JavaScript + ECharts             │
└────────────────────────┬────────────────────────────┘
                         │ HTTP 请求/响应
┌────────────────────────┴────────────────────────────┐
│                  Flask 应用服务器                       │
│                                                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │ auth_bp  │  │ user_bp  │  │ admin_bp │   ← 路由层  │
│  │ (认证)   │  │ (用户端) │  │ (管理端) │  (Controller)│
│  └────┬─────┘  └────┬─────┘  └────┬─────┘           │
│       │              │              │                  │
│  ┌────┴──────────────┴──────────────┴─────┐          │
│  │           Models（数据模型层）            │  ← Model │
│  │   User  │  MedicalBeautyData  │  Feedback│          │
│  └────────────────────┬───────────────────┘          │
│                       │                               │
│  ┌────────────────────┴───────────────────┐          │
│  │         Templates（模板层）              │  ← View  │
│  │    base.html + 各页面模板               │          │
│  └────────────────────────────────────────┘          │
└────────────────────────┬────────────────────────────┘
                         │ SQL 查询
┌────────────────────────┴────────────────────────────┐
│               MySQL 数据库服务器                       │
│          meituan_medical_beauty 数据库                 │
└─────────────────────────────────────────────────────┘
```

**三个 Blueprint 的职责划分：**

| Blueprint | URL 前缀 | 职责 |
|-----------|---------|------|
| `auth_bp` | `/auth` | 用户认证（登录、注册、退出） |
| `user_bp` | `/` | 用户端页面和数据 API |
| `admin_bp` | `/admin` | 管理后台所有功能 |

### 4.2 项目目录结构

```
meituan_medical_beauty/
│
├── app.py                      # Flask 应用入口，create_app 工厂函数
├── config.py                   # 配置文件（数据库连接、密钥、上传限制）
├── init_db.py                  # 数据库初始化脚本（建表、导入数据、创建管理员）
├── run_local_server.py         # SQLite 模式快速启动脚本
├── requirements.txt            # Python 依赖清单
├── 启动项目.bat                 # Windows 一键启动脚本
├── README.md                   # 项目说明文档（本文件）
├── 优化记录.md                  # 优化改进记录文档
│
├── models/                     # 数据模型层（SQLAlchemy ORM）
│   ├── __init__.py             # 初始化 db 实例，导入所有模型
│   ├── user.py                 # 用户模型（User）
│   ├── medical_beauty.py       # 医美数据模型（MedicalBeautyData）
│   └── feedback.py             # 留言模型（Feedback）
│
├── routes/                     # 路由层（Flask Blueprint）
│   ├── __init__.py             # 路由包初始化
│   ├── auth.py                 # 认证路由（登录、注册、退出）
│   ├── user.py                 # 用户端路由（页面 + 数据 API）
│   └── admin.py                # 管理端路由（后台管理全部功能）
│
├── templates/                  # Jinja2 模板目录
│   ├── base.html               # 基础模板（导航栏、Flash 消息、资源引用）
│   ├── auth/
│   │   ├── login.html          # 登录页面
│   │   └── register.html       # 注册页面
│   ├── user/
│   │   ├── index.html          # 数据概览仪表盘
│   │   ├── category.html       # 按品类分析
│   │   ├── city.html           # 按城市分析
│   │   ├── price.html          # 按价格带分析
│   │   └── feedback.html       # 留言反馈
│   └── admin/
│       ├── dashboard.html      # 管理后台首页
│       ├── users.html          # 用户管理
│       ├── data.html           # 数据管理
│       ├── feedbacks.html      # 留言管理
│       ├── profile.html        # 个人中心
│       └── settings.html       # 系统设置
│
├── static/                     # 静态资源目录
│   ├── css/
│   │   └── style.css           # 自定义样式（卡片动画、导航高亮、响应式）
│   ├── vendor/                 # 第三方库本地化资源
│   │   ├── bootstrap.min.css
│   │   ├── bootstrap.bundle.min.js
│   │   ├── bootstrap-icons.css
│   │   ├── echarts.min.js
│   │   └── fonts/
│   │       ├── bootstrap-icons.woff
│   │       └── bootstrap-icons.woff2
│   └── uploads/                # 用户上传文件目录（留言截图）
│
└── deploy/                     # 部署相关文件
    ├── 一键部署.bat             # Windows 一键部署脚本（管理员权限运行）
    └── （安装包：python-3.12.9-amd64.exe、mysql-9.2.0-winx64.zip）
```

### 4.3 数据库设计

系统数据库名为 `meituan_medical_beauty`，采用 UTF-8（`utf8mb4`）字符集。共设计三张数据表：

#### 4.3.1 用户表（users）

存储系统用户的账号信息和权限。

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 用户 ID |
| `username` | VARCHAR(50) | UNIQUE, NOT NULL | 用户名（登录标识） |
| `password_hash` | VARCHAR(256) | NOT NULL | 密码哈希值（PBKDF2-SHA256） |
| `name` | VARCHAR(50) | DEFAULT '' | 用户姓名（显示名称） |
| `role` | VARCHAR(10) | DEFAULT 'user' | 角色（`user` 普通用户 / `admin` 管理员） |
| `status` | SMALLINT | DEFAULT 1 | 账号状态（`1` 启用 / `0` 禁用） |
| `created_at` | DATETIME | DEFAULT CURRENT_TIMESTAMP | 注册时间 |

#### 4.3.2 医美数据表（medical_beauty_data）

存储从美团平台采集的医美项目数据，是系统的核心数据表。

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 数据 ID |
| `platform` | VARCHAR(20) | — | 平台名称 |
| `city` | VARCHAR(20) | INDEX | 城市 |
| `category` | VARCHAR(30) | INDEX | 项目品类（如：皮肤管理、注射美容） |
| `sub_category` | VARCHAR(30) | — | 项目子类（如：补水保湿、玻尿酸） |
| `project_name` | VARCHAR(200) | — | 项目名称 |
| `list_price` | DECIMAL(10,2) | — | 标价（元） |
| `actual_price` | DECIMAL(10,2) | — | 到手价（元） |
| `discount_rate` | DECIMAL(5,4) | — | 折扣率（0~1） |
| `monthly_sales` | INT | DEFAULT 0 | 月销量 |
| `review_count` | INT | DEFAULT 0 | 评价数 |
| `rating` | DECIMAL(3,2) | — | 评分（0~5） |
| `installment` | SMALLINT | DEFAULT 0 | 是否支持分期（1 是 / 0 否） |
| `new_customer` | SMALLINT | DEFAULT 0 | 新客标识（1 是 / 0 否） |
| `store_type` | VARCHAR(10) | — | 门店类型 |
| `channel` | VARCHAR(20) | — | 渠道 |
| `activity_tag` | VARCHAR(30) | — | 活动标签 |
| `price_diff` | DECIMAL(10,2) | — | 价差（标价 - 到手价） |
| `price_range` | VARCHAR(20) | INDEX | 价格带（如：0-100、100-500） |

**索引设计：** 在 `city`、`category`、`price_range` 三个常用筛选字段上建立索引，提升按维度查询的性能。

#### 4.3.3 留言表（feedbacks）

存储用户提交的留言反馈。

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 留言 ID |
| `user_id` | INT | FOREIGN KEY → users.id, NOT NULL | 留言用户 ID |
| `content` | TEXT | NOT NULL | 留言内容 |
| `image_path` | VARCHAR(256) | NULLABLE | 上传截图路径（相对于 static 目录） |
| `created_at` | DATETIME | DEFAULT CURRENT_TIMESTAMP | 留言时间 |

**表间关系：**

- `feedbacks.user_id` → `users.id`（多对一外键关系）
- User 模型通过 `db.relationship('Feedback', backref='user', lazy='dynamic')` 建立一对多关联

### 4.4 接口设计

#### 4.4.1 认证模块路由（auth_bp，前缀 /auth）

| 路径 | 方法 | 功能 | 权限 | 返回 |
|------|------|------|------|------|
| `/auth/login` | GET | 显示登录页面 | 无（未登录可访问） | HTML 页面 |
| `/auth/login` | POST | 处理登录请求 | 无 | 重定向（成功→首页，失败→登录页） |
| `/auth/register` | GET | 显示注册页面 | 无 | HTML 页面 |
| `/auth/register` | POST | 处理注册请求 | 无 | 重定向（成功→登录页，失败→注册页） |
| `/auth/logout` | GET | 退出登录 | 需登录 | 重定向→登录页 |

#### 4.4.2 用户端路由（user_bp，无前缀）

**页面路由：**

| 路径 | 方法 | 功能 | 权限 | 返回 |
|------|------|------|------|------|
| `/` | GET | 数据概览仪表盘 | 需登录 | HTML 页面 |
| `/category` | GET | 按品类分析页面 | 需登录 | HTML 页面（含品类下拉列表） |
| `/city` | GET | 按城市分析页面 | 需登录 | HTML 页面（含城市下拉列表） |
| `/price` | GET | 按价格带分析页面 | 需登录 | HTML 页面（含价格带下拉列表） |
| `/feedback` | GET | 留言反馈页面 | 需登录 | HTML 页面（含留言表单和历史记录） |
| `/feedback` | POST | 提交留言 | 需登录 | 重定向→留言页面 |

**数据 API 路由：**

| 路径 | 方法 | 功能 | 参数 | 返回数据 |
|------|------|------|------|---------|
| `/api/chart/overview` | GET | 首页概览数据 | 无 | `overview`（四项指标）、`top_categories`（TOP5 品类）、`top_cities`（TOP10 城市）、`price_distribution`（价格带分布）、`store_distribution`（门店类型分布） |
| `/api/chart/category` | GET | 品类维度数据 | `category` | `sub_sales`（子类销量）、`sub_price`（子类均价）、`rating_dist`（评分分布） |
| `/api/chart/city` | GET | 城市维度数据 | `city` | `category_sales`（品类销量）、`price_distribution`（价格带分布）、`store_distribution`（门店类型分布） |
| `/api/chart/price` | GET | 价格带维度数据 | `price_range` | `category_distribution`（品类分布）、`city_distribution`（城市分布 TOP10）、`discount_distribution`（折扣率分布） |

#### 4.4.3 管理端路由（admin_bp，前缀 /admin）

| 路径 | 方法 | 功能 | 权限 | 返回 |
|------|------|------|------|------|
| `/admin/` | GET | 管理后台首页 | 管理员 | HTML 页面（含统计数据） |
| `/admin/users` | GET | 用户管理页面 | 管理员 | HTML 页面（用户列表） |
| `/admin/users/toggle/<user_id>` | POST | 启用/禁用用户 | 管理员 | JSON `{success, message, status}` |
| `/admin/users/role/toggle/<user_id>` | POST | 切换用户角色 | 管理员 | JSON `{success, message, role}` |
| `/admin/data` | GET | 数据管理页面 | 管理员 | HTML 页面（数据统计） |
| `/admin/data` | POST | 上传数据/清空数据 | 管理员 | 重定向→数据管理页 |
| `/admin/feedbacks` | GET | 留言管理页面 | 管理员 | HTML 页面（留言列表） |
| `/admin/profile` | GET | 个人中心页面 | 管理员 | HTML 页面 |
| `/admin/profile` | POST | 修改个人信息/密码 | 管理员 | 重定向→个人中心 |
| `/admin/settings` | GET | 系统设置页面 | 管理员 | HTML 页面 |
| `/admin/settings` | POST | 保存系统设置 | 管理员 | 重定向→系统设置 |

### 4.5 前端页面设计

#### 4.5.1 基础模板（base.html）

所有页面继承自 `base.html`，包含以下公共元素：

- **顶部固定导航栏：** 品牌 Logo、根据用户角色动态渲染的导航菜单、用户信息、退出按钮
- **Flash 消息区域：** 自动显示操作结果提示（成功/失败/警告）
- **全局资源引用：** Bootstrap CSS/JS、Bootstrap Icons、ECharts、自定义样式
- **模板块（Block）：** `title`（页面标题）、`extra_css`（额外样式）、`content`（主内容）、`extra_js`（额外脚本）

#### 4.5.2 用户端页面

| 页面 | 布局 | 核心组件 | 图表类型 | 交互方式 |
|------|------|---------|---------|---------|
| 数据概览 | 4 列统计卡片 + 2×2 图表网格 | 统计卡片、ECharts 图表 | 柱状图、横向柱状图、环形饼图 | 页面加载自动请求 API 渲染 |
| 按品类分析 | 下拉选择器 + 2+1 图表布局 | 下拉框、三张图表 | 柱状图、折线面积图 | 选择品类后 AJAX 加载数据 |
| 按城市分析 | 下拉选择器 + 1+2 图表布局 | 下拉框、三张图表 | 柱状图、环形饼图 | 选择城市后 AJAX 加载数据 |
| 按价格带分析 | 下拉选择器 + 2+1 图表布局 | 下拉框、三张图表 | 柱状图、横向柱状图、折线面积图 | 选择价格带后 AJAX 加载数据 |
| 留言反馈 | 左右两栏（表单 + 历史记录） | 文本域、文件上传、列表 | 无 | 表单提交（同步 POST） |

#### 4.5.3 管理端页面

| 页面 | 布局 | 核心组件 | 交互方式 |
|------|------|---------|---------|
| 管理仪表盘 | 5 列统计卡片 + 2×2 图表 + 2 列信息区 | 统计卡片、图表、快捷入口、系统信息表 | 页面加载自动渲染 |
| 用户管理 | 全宽数据表格 | 表格、状态/角色徽章、操作按钮 | AJAX 实时切换状态和角色（无需刷新页面） |
| 数据管理 | 左右两栏（操作 + 统计） | 文件上传表单、清空按钮（含确认弹窗）、统计表格 | 表单提交（同步 POST） |
| 留言管理 | 全宽数据表格 | 表格、缩略图 | 只读浏览 |
| 个人中心 | 左右两栏（信息 + 密码） | 表单 | 表单提交（同步 POST） |
| 系统设置 | 单栏表单 | 复选框（图表配置）、文本框（系统名称） | 表单提交（同步 POST） |

---

## 五、系统实现

### 5.1 开发环境配置

1. **安装 Python 3.12.9：** 从官网下载安装包，勾选"Add Python to PATH"
2. **安装 MySQL 9.2.0：** 使用 ZIP 免安装版，解压到 `C:\mysql-9.2.0-winx64\`
3. **创建数据库：** `CREATE DATABASE meituan_medical_beauty CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;`
4. **安装 Python 依赖：** `pip install -r requirements.txt`
5. **初始化数据库：** `python init_db.py`

### 5.2 后端核心实现

#### 5.2.1 Flask 应用工厂模式（create_app）

系统采用 Flask 推荐的应用工厂模式，在 `app.py` 的 `create_app()` 函数中完成所有初始化工作：

```python
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)

    # 注册三个 Blueprint
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # 全局请求钩子：禁用账号即时失效
    @app.before_request
    def check_user_status():
        ...

    return app
```

**设计要点：**
- `Config` 类集中管理配置，支持环境变量覆盖（`DATABASE_URL`、`SECRET_KEY`）
- `db` 和 `login_manager` 延迟初始化，避免循环导入
- 三个 Blueprint 分别注册，各自拥有独立的 URL 命名空间

#### 5.2.2 用户认证与权限控制

系统的认证与权限控制分为四个层次：

**第一层 — Flask-Login 会话管理：**

```python
login_manager = LoginManager()
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
```

**第二层 — @login_required 装饰器：** 所有需要登录的页面和 API 均使用此装饰器，未登录用户自动重定向到登录页。

**第三层 — admin_required 自定义装饰器：** 管理端所有路由使用此装饰器，非管理员用户访问时重定向到用户首页：

```python
def admin_required(f):
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if not current_user.is_admin:
            flash('您没有管理员权限', 'danger')
            return redirect(url_for('user.index'))
        return f(*args, **kwargs)
    return decorated
```

**第四层 — before_request 账号状态校验：** 全局请求钩子检查当前用户的账号状态，被禁用的用户在下一次请求时立即失效：

```python
@app.before_request
def check_user_status():
    if current_user.is_authenticated and getattr(current_user, 'status', 1) != 1:
        logout_user()
        flash('账号已被禁用，请联系管理员', 'warning')
        return redirect(url_for('auth.login'))
```

#### 5.2.3 数据 API 实现

数据 API 是前端图表的数据来源，采用 JSON 格式响应。以概览 API 为例，展示其 SQL 聚合查询逻辑：

```python
@user_bp.route('/api/chart/overview')
@login_required
def api_overview():
    # 基础统计
    total_projects = MedicalBeautyData.query.count()
    total_sales = db.session.query(func.sum(MedicalBeautyData.monthly_sales)).scalar() or 0
    avg_rating = db.session.query(func.avg(MedicalBeautyData.rating)).scalar() or 0

    # 聚合查询：热门品类TOP5
    top_categories = db.session.query(
        MedicalBeautyData.category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.category)\
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc())\
     .limit(5).all()

    return jsonify({...})
```

**四个数据 API 的查询维度：**

| API | 筛选条件 | 聚合查询内容 |
|-----|---------|-------------|
| `/api/chart/overview` | 无（全量） | 总项目数、总销量、平均评分、平均折扣率、品类 TOP5、城市 TOP10、价格带分布、门店类型分布 |
| `/api/chart/category` | `category=品类名` | 子类销量（SUM + GROUP BY）、子类均价（AVG + GROUP BY）、评分分布（COUNT + GROUP BY） |
| `/api/chart/city` | `city=城市名` | 品类销量（SUM + GROUP BY）、价格带分布（COUNT + GROUP BY）、门店类型分布（COUNT + SUM + GROUP BY） |
| `/api/chart/price` | `price_range=价格带` | 品类分布（COUNT + GROUP BY）、城市分布 TOP10（COUNT + GROUP BY + LIMIT）、折扣率分布（COUNT + GROUP BY） |

#### 5.2.4 数据导入流程

Excel 数据导入是管理端的核心功能，完整流程如下：

```
上传 Excel 文件
    ↓
secure_filename() 安全处理文件名
    ↓
保存到 static/uploads/ 临时目录
    ↓
pd.read_excel() 读取为 DataFrame
    ↓
df.rename(columns=COLUMN_MAP) 中文列名 → 英文字段名
    ↓
df['monthly_sales'].fillna(0).astype(int) 等数据清洗
    ↓
df.to_dict('records') 转为字典列表
    ↓
每 500 条一批 bulk_insert_mappings() 批量入库
    ↓
os.remove() 删除临时文件
```

**Excel 列名映射表：**

| Excel 中文列名 | 数据库英文字段 |
|---------------|--------------|
| 平台 | platform |
| 城市 | city |
| 项目品类 | category |
| 项目子类 | sub_category |
| 项目名称 | project_name |
| 标价 | list_price |
| 到手价 | actual_price |
| 折扣率 | discount_rate |
| 月销量 | monthly_sales |
| 评价数 | review_count |
| 评分 | rating |
| 是否分期 | installment |
| 新客标识 | new_customer |
| 门店类型 | store_type |
| 渠道 | channel |
| 活动标签 | activity_tag |
| 价差 | price_diff |
| 价格带 | price_range |

### 5.3 前端核心实现

#### 5.3.1 基础模板与导航系统

`base.html` 是所有页面的基础模板，导航栏根据用户角色动态渲染不同菜单：

- **管理员导航：** 管理首页 → 数据可视化（下拉：数据概览/按品类/按城市/按价格带） → 用户管理 → 数据管理 → 留言管理 → 系统设置 → 个人中心 → 退出
- **普通用户导航：** 数据概览 → 按品类 → 按城市 → 按价格带 → 留言反馈 → 退出

导航高亮通过 `request.endpoint` 判断当前页面，动态添加 `active` 类名实现。

#### 5.3.2 ECharts 图表渲染

以数据概览页（`user/index.html`）为例，说明 ECharts 图表的渲染流程：

```javascript
document.addEventListener('DOMContentLoaded', function() {
    // 1. Fetch API 异步请求后端数据
    fetch('/api/chart/overview')
        .then(r => r.json())
        .then(data => {
            // 2. 更新统计卡片
            document.getElementById('stat-total').textContent = data.overview.total_projects.toLocaleString();

            // 3. 初始化 ECharts 实例
            var catChart = echarts.init(document.getElementById('chart-top-categories'));

            // 4. 设置图表配置
            catChart.setOption({
                tooltip: { trigger: 'axis' },
                xAxis: { type: 'category', data: data.top_categories.names },
                yAxis: { type: 'value', name: '月销量' },
                series: [{ type: 'bar', data: data.top_categories.values }]
            });

            // 5. 注册窗口 resize 事件，实现响应式
            window.addEventListener('resize', function() {
                catChart.resize();
            });
        });
});
```

**图表配色方案：** 系统采用 ECharts 默认主题配色，各图表主色调如下：

| 图表 | 主色 | 色值 |
|------|------|------|
| 品类销量柱状图 | 蓝色 | `#5470c6` |
| 城市销量柱状图 | 绿色 | `#91cc75` |
| 子类价格柱状图 | 红色 | `#ee6666` |
| 评分折线图 | 黄色 | `#fac858` |
| 折扣率折线图 | 青色 | `#73c0de` |

#### 5.3.3 响应式布局

系统基于 Bootstrap 5 栅格系统实现响应式布局：

- **统计卡片：** `col-md-3`（中屏4列）自动堆叠为移动端单列
- **图表区域：** `col-md-6`（中屏2列）在移动端自动变为单列全宽
- **表单布局：** `col-md-6`（左右两栏）在移动端堆叠
- **导航栏：** `navbar-expand-lg`，大屏横排展开，小屏折叠为汉堡菜单

#### 5.3.4 AJAX 异步交互

用户管理页面的启用/禁用和角色切换采用 AJAX 实现，无需刷新页面即可实时更新状态：

```javascript
function toggleUser(userId) {
    fetch('/admin/users/toggle/' + userId, { method: 'POST' })
        .then(r => r.json())
        .then(data => {
            if (data.success) {
                // 直接更新 DOM 中的徽章和按钮
                var badge = document.getElementById('status-badge-' + userId);
                badge.className = data.status === 1 ? 'badge bg-success' : 'badge bg-secondary';
                badge.textContent = data.status === 1 ? '启用' : '禁用';
            }
        });
}
```

### 5.4 关键模块核心函数

| 模块 | 核心函数 / 方法 | 功能说明 |
|------|----------------|---------|
| `app.py` | `create_app()` | Flask 应用工厂，完成扩展初始化、蓝图注册、全局钩子设置 |
| `app.py` | `check_user_status()` | before_request 钩子，禁用账号即时失效 |
| `models/user.py` | `User.set_password()` | 使用 PBKDF2-SHA256 对密码进行哈希加密 |
| `models/user.py` | `User.check_password()` | 校验用户输入的密码是否与存储的哈希值匹配 |
| `models/user.py` | `User.is_admin` | 属性方法，判断用户是否为管理员 |
| `routes/auth.py` | `login()` | 处理登录逻辑，验证密码和账号状态，按角色跳转 |
| `routes/auth.py` | `register()` | 处理注册逻辑，校验输入并创建用户 |
| `routes/user.py` | `api_overview()` | 概览数据 API，执行多维度聚合查询 |
| `routes/user.py` | `api_category()` | 品类维度数据 API，按品类筛选后聚合 |
| `routes/user.py` | `api_city()` | 城市维度数据 API，按城市筛选后聚合 |
| `routes/user.py` | `api_price()` | 价格带维度数据 API，按价格带筛选后聚合 |
| `routes/admin.py` | `admin_required()` | 管理员权限装饰器，非管理员自动重定向 |
| `routes/admin.py` | `data()` | 数据管理，Excel 上传解析入库和数据清空 |
| `routes/admin.py` | `toggle_user()` | AJAX 接口，切换用户启用/禁用状态 |
| `routes/admin.py` | `toggle_user_role()` | AJAX 接口，切换用户角色 |
| `init_db.py` | `init_database()` | 数据库初始化：建表、创建管理员、导入 Excel 数据 |

---

## 六、系统优化

本章记录系统开发过程中的优化改进，每项优化均包含问题描述、解决方案和效果说明。

### 6.1 静态资源本地化 — 解决页面白屏加载慢问题

**问题：** 系统原通过外部 CDN（`cdn.bootcdn.net`）加载 Bootstrap CSS/JS、Bootstrap Icons 和 ECharts（共约 1.7MB），网络不佳时浏览器需等待全部外部资源下载完毕才能渲染页面，导致严重的白屏等待。

**方案：** 将全部 CDN 资源下载到项目本地 `static/vendor/` 目录，修改 `base.html` 模板中 4 处 CDN 链接为 Flask 本地静态文件路径 `url_for('static', filename='vendor/...')`。

**效果：**
- 页面加载不再依赖外部网络，消除 CDN 不可用或慢速导致的白屏
- 所有静态资源从 localhost 加载，页面秒开
- 系统在离线或弱网环境下完全可用

**涉及文件：** `templates/base.html`、`static/vendor/`（6 个静态文件）

### 6.2 ECharts 容器时机优化 — 修复图表缩小问题

**问题：** "按品类/按城市/按价格带"页面中，图表区域初始为 `display: none`。在 `DOMContentLoaded` 时即执行 `echarts.init()`，导致图表在隐藏容器中拿到异常尺寸（宽高为 0），表现为图表很小，需手动缩放浏览器才恢复正常。

**方案：** 将图表初始化改为"显示后初始化（懒初始化）"策略：

1. 页面首次进入不立即初始化图表实例
2. 选择筛选项并显示图表区域（`display: block`）后再执行 `echarts.init()`
3. `setOption()` 后再执行一次 `requestAnimationFrame(resize)`，确保布局稳定
4. 保留窗口 `resize` 事件响应式处理

**效果：** 图表首次显示即为正确尺寸，无需用户手动缩放浏览器。

**涉及文件：** `templates/user/category.html`、`templates/user/city.html`、`templates/user/price.html`

### 6.3 分类页交互优化 — 默认项自动加载 + 加载态 + 防白闪

**问题：** "按品类/按城市/按价格带"页面首次进入时，未选择条件会出现空白图表区域，交互体验不连贯。

**方案：**

1. 页面加载后默认选中下拉框首个有效选项，并自动请求数据
2. 抽离 `loadXxxData()` 方法，统一切换逻辑
3. 请求期间使用 `ECharts.showLoading()` 显示加载态
4. 请求参数追加时间戳 `&_r=Date.now()`，降低缓存影响
5. 引入 `ENABLE_CHART_REBUILD_ON_CHANGE` 开关控制切换行为，默认值设为 `false`，采用"复用实例 + 轻遮罩加载"方案避免白闪

**效果：**
- 页面进入即有可视化内容，消除"空白等待"
- 切换筛选项时有明确加载反馈，不再出现整屏白闪

**涉及文件：** `templates/user/category.html`、`templates/user/city.html`、`templates/user/price.html`

### 6.4 权限控制补强 — 禁用账号即时失效 + 管理员角色切换

**问题：**

1. 用户被管理员禁用后，若已登录，旧 Session 可继续使用系统
2. 用户管理页仅支持启用/禁用，缺少角色管理能力

**方案：**

1. 在 `app.py` 的 `before_request` 钩子中增加账号状态检查，已登录但 `status != 1` 的用户立即 `logout_user()` 并重定向到登录页
2. 新增管理员接口 `POST /admin/users/role/toggle/<user_id>`，支持普通用户与管理员角色互转（限制不能修改自己的角色）
3. 更新用户管理前端表格，新增角色切换按钮与 AJAX 交互逻辑

**效果：**
- 被禁用账号下次请求即时失效，权限控制更闭环
- 管理后台具备完整的角色管理能力

**涉及文件：** `app.py`、`routes/admin.py`、`templates/admin/users.html`

### 6.5 新增 Windows 一键启动脚本

**问题：** 项目原有启动脚本 `启动项目.command` 为 macOS 专用（Bash shell），Windows 环境下无法直接运行，需手动在终端逐条输入命令。

**方案：** 新增 `启动项目.bat` Windows 批处理脚本，与原 macOS 脚本功能对等：

| 功能 | 实现方式 |
|------|---------|
| 首次运行自动安装依赖 | 检查 `.startup_initialized` 标志文件 |
| 首次运行自动初始化数据库 | 调用 `python init_db.py` |
| 自动打开浏览器 | `start http://localhost:5001` |
| 启动 Flask 服务 | `python app.py` |
| 强制重新初始化 | 支持 `--init` 参数 |

**效果：** Windows 用户双击 `启动项目.bat` 即可一键完成依赖安装、数据库初始化、浏览器打开和服务启动。

**涉及文件：** `启动项目.bat`

---

## 七、系统测试

### 7.1 功能测试

#### 7.1.1 认证模块测试

| 测试编号 | 测试项 | 测试步骤 | 预期结果 |
|---------|--------|---------|---------|
| T01 | 正常登录 | 输入正确的用户名和密码，点击登录 | 管理员跳转管理后台，普通用户跳转数据概览 |
| T02 | 错误密码登录 | 输入正确用户名但错误密码 | 提示"用户名或密码错误"，停留在登录页 |
| T03 | 禁用账号登录 | 使用被禁用的账号登录 | 提示"账号已被禁用" |
| T04 | 正常注册 | 填写用户名、密码和确认密码 | 注册成功，跳转登录页 |
| T05 | 重复用户名注册 | 使用已存在的用户名注册 | 提示"用户名已存在" |
| T06 | 密码不一致注册 | 两次输入不同密码 | 提示"两次密码输入不一致" |
| T07 | 退出登录 | 点击导航栏退出按钮 | 清除会话，跳转登录页 |
| T08 | 未登录访问 | 未登录直接访问数据概览 | 自动跳转登录页，提示"请先登录" |

#### 7.1.2 用户端功能测试

| 测试编号 | 测试项 | 测试步骤 | 预期结果 |
|---------|--------|---------|---------|
| T09 | 数据概览加载 | 登录后访问首页 | 四项指标正确显示，四张图表正常渲染 |
| T10 | 按品类分析 | 选择品类下拉框中的选项 | 三张图表加载并正确显示对应品类的数据 |
| T11 | 品类默认加载 | 进入按品类页面 | 自动选中第一个品类并加载数据 |
| T12 | 按城市分析 | 选择城市下拉框中的选项 | 三张图表正确显示对应城市的数据 |
| T13 | 按价格带分析 | 选择价格带下拉框中的选项 | 三张图表正确显示对应价格带的数据 |
| T14 | 提交留言 | 输入留言内容并提交 | 提示"留言提交成功"，留言出现在历史记录中 |
| T15 | 带图片留言 | 输入内容并上传截图后提交 | 留言和截图均正确保存和显示 |
| T16 | 空内容留言 | 不输入内容直接提交 | 提示"留言内容不能为空" |

#### 7.1.3 管理端功能测试

| 测试编号 | 测试项 | 测试步骤 | 预期结果 |
|---------|--------|---------|---------|
| T17 | 管理仪表盘 | 管理员登录后访问管理首页 | 五项统计指标和图表正确显示 |
| T18 | 用户列表显示 | 访问用户管理页 | 所有用户按注册时间倒序显示 |
| T19 | 禁用用户 | 点击某用户的"禁用"按钮 | 状态徽章变为"禁用"，按钮变为"启用" |
| T20 | 启用用户 | 点击被禁用用户的"启用"按钮 | 状态恢复为"启用" |
| T21 | 切换角色 | 点击"设为管理员"按钮 | 角色徽章变为"管理员" |
| T22 | 禁止禁用自己 | 管理员尝试禁用自己 | 当前用户行显示"当前用户"，无操作按钮 |
| T23 | 上传 Excel | 上传正确格式的 Excel 文件 | 提示"成功导入 N 条数据" |
| T24 | 上传非 Excel | 上传 .txt 文件 | 提示"请上传 Excel 文件" |
| T25 | 清空数据 | 点击清空并确认 | 数据总量变为 0 |
| T26 | 修改姓名 | 在个人中心修改姓名并保存 | 提示"信息更新成功"，导航栏显示新姓名 |
| T27 | 修改密码 | 输入正确旧密码和新密码 | 提示"密码修改成功" |
| T28 | 旧密码错误 | 输入错误的旧密码 | 提示"原密码不正确" |
| T29 | 权限拦截 | 普通用户直接访问 /admin/ | 提示"您没有管理员权限"，重定向用户首页 |
| T30 | 禁用即时失效 | 管理员禁用已登录用户 → 该用户刷新页面 | 被禁用用户自动退出，跳转登录页 |

### 7.2 兼容性测试

| 浏览器 | 版本 | 测试结果 |
|--------|------|---------|
| Google Chrome | 120+ | 页面布局正常，图表渲染正确，交互流畅 |
| Microsoft Edge | 120+ | 页面布局正常，图表渲染正确，交互流畅 |
| Mozilla Firefox | 120+ | 页面布局正常，图表渲染正确，交互流畅 |

以上浏览器均支持 ES6+、Fetch API、CSS3 Flexbox/Grid 等本系统使用的前端技术。

### 7.3 性能测试说明

- **数据导入性能：** 采用每 500 条批量提交（`bulk_insert_mappings`），避免逐条插入导致的性能问题
- **页面加载性能：** 静态资源本地化后，页面首次加载时间显著降低（无需等待 CDN）
- **图表渲染性能：** ECharts 懒初始化策略避免了隐藏容器下的无效渲染

---

## 八、部署说明

### 8.1 环境要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10 / 11 |
| Python | 3.12.x |
| MySQL | 9.2.0（ZIP 免安装版） |
| 磁盘空间 | 约 500MB（含安装包） |

### 8.2 一键部署（推荐）

适用于**全新电脑**的首次部署：

1. 拷贝整个项目目录到目标电脑
2. 将 `python-3.12.9-amd64.exe` 和 `mysql-9.2.0-winx64.zip` 放到 `deploy/` 目录
3. 右键 `deploy/一键部署.bat`，选择**"以管理员身份运行"**
4. 脚本自动完成以下步骤：
   - [1/6] 检查并安装 Python 3.12.9
   - [2/6] 解压 MySQL 到 `C:\mysql-9.2.0-winx64\`
   - [3/6] 初始化 MySQL 数据目录和配置文件
   - [4/6] 注册并启动 MySQL Windows 服务
   - [5/6] 创建 `meituan_medical_beauty` 数据库
   - [6/6] 安装 Python 依赖包（优先使用清华镜像源）
   - [额外] 初始化数据库表和导入数据
5. 部署完成后提示是否立即启动项目

### 8.3 手动部署步骤

如果一键部署脚本不适用，可按以下步骤手动部署：

```powershell
# 1. 安装 Python 依赖
pip install -r requirements.txt

# 2. 确保 MySQL 服务已启动，并创建数据库
mysql -u root -e "CREATE DATABASE IF NOT EXISTS meituan_medical_beauty CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# 3. 初始化数据库表和管理员账号
python init_db.py

# 4. 启动项目
python app.py
```

### 8.4 快速启动（日常使用）

部署完成后，日常使用只需双击项目根目录的 `启动项目.bat`：

- 首次运行：自动安装依赖 + 初始化数据库 + 打开浏览器 + 启动服务
- 后续运行：直接打开浏览器 + 启动服务
- 强制重新初始化：`启动项目.bat --init`

### 8.5 免 MySQL 本地体验（SQLite 模式）

如果只想快速查看页面效果，无需安装 MySQL：

```powershell
python run_local_server.py
```

该脚本使用 SQLite 作为数据库（`sqlite:///meituan_medical_beauty.db`），无需额外安装数据库服务。

### 8.6 默认账号

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 执行 `init_db.py` 后自动创建 |
| 普通用户 | — | — | 通过注册页面自行注册 |

### 8.7 关键配置

| 配置项 | 默认值 | 环境变量覆盖 |
|--------|--------|-------------|
| 数据库连接 | `mysql+pymysql://root@localhost:3306/meituan_medical_beauty?charset=utf8mb4` | `DATABASE_URL` |
| Flask 密钥 | `meituan-medical-beauty-2024` | `SECRET_KEY` |
| 上传文件大小限制 | 16MB | 修改 `config.py` 中的 `MAX_CONTENT_LENGTH` |
| 服务端口 | 5001 | 修改 `app.py` 中的 `port` 参数 |

### 8.8 常见问题与解决

| 问题 | 解决方案 |
|------|---------|
| 启动后提示数据库连接失败 | 确认 MySQL 服务已启动（`net start MySQL`），且数据库 `meituan_medical_beauty` 已创建 |
| 能打开页面但没有管理员账号 | 重新执行 `python init_db.py`，会自动补创建 admin/admin123 |
| 登录后提示账号被禁用 | 该账号已被管理员禁用，需管理员在用户管理中重新启用 |
| Excel 导入失败 | 检查 Excel 列名是否与系统要求的 18 列中文名一致 |
| 一键部署提示权限不足 | 需右键脚本选择"以管理员身份运行" |
| pip 安装超时 | 脚本已配置清华镜像源加速，如仍失败可手动运行 `pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple` |

---

## 九、项目总结

### 9.1 完成的功能清单

| 模块 | 功能 | 完成状态 |
|------|------|---------|
| 用户认证 | 登录、注册、退出、角色分离 | 已完成 |
| 数据概览 | 四项指标 + 四张图表 | 已完成 |
| 按品类分析 | 子类销量、子类均价、评分分布 | 已完成 |
| 按城市分析 | 品类销量、价格带分布、门店类型 | 已完成 |
| 按价格带分析 | 品类分布、城市分布、折扣率分布 | 已完成 |
| 留言反馈 | 文字留言、图片上传、历史查看 | 已完成 |
| 管理仪表盘 | 五项统计 + 图表 + 快捷操作 | 已完成 |
| 用户管理 | 列表、启用/禁用、角色切换 | 已完成 |
| 数据管理 | Excel 导入、数据统计、数据清空 | 已完成 |
| 留言管理 | 全部留言查看 | 已完成 |
| 个人中心 | 修改姓名、修改密码 | 已完成 |
| 系统设置 | 图表配置、系统名称 | 已完成 |
| 一键部署 | Windows 自动化部署脚本 | 已完成 |

### 9.2 技术亮点

1. **应用工厂模式：** 采用 Flask `create_app()` 工厂函数，配合 Blueprint 模块化，代码组织清晰，易于扩展
2. **四层权限控制体系：** Flask-Login 会话 → `@login_required` → `@admin_required` → `before_request` 状态校验，实现从页面访问到账号状态的全方位权限管控
3. **ECharts 懒初始化：** 解决隐藏容器下图表尺寸异常的通用问题，采用"显示后初始化 + requestAnimationFrame resize"策略
4. **Excel 批量导入：** pandas 读取 + 中英文列名映射 + 数据清洗 + 500 条批量入库，高效处理大量数据
5. **静态资源本地化：** 消除 CDN 依赖，实现离线可用
6. **AJAX 实时交互：** 用户管理页面的状态切换和角色切换采用 AJAX，无需页面刷新
7. **一键部署方案：** bat 脚本自动安装 Python、MySQL、依赖包并初始化数据库，降低部署门槛

### 9.3 不足与展望

**当前不足：**

1. 数据来源单一，仅支持 Excel 手动导入，未实现自动化数据采集
2. 未实现数据导出功能（如导出 PDF 报告或 Excel 分析结果）
3. 系统设置页面为预留框架，部分配置项尚未实现持久化存储
4. 缺少数据分页功能，大数据量下可能影响加载性能
5. 未实现用户端的密码修改和个人信息编辑功能

**未来展望：**

1. 引入定时爬虫或 API 对接，实现数据自动采集和更新
2. 增加更多分析维度，如时间趋势分析、竞品对比分析
3. 引入机器学习模型，实现价格预测和销量预测
4. 支持数据导出和报告生成功能
5. 增加系统日志和操作审计功能
6. 考虑引入 Redis 缓存，优化高频查询性能

### 9.4 依赖清单

| 包名 | 版本 | 用途 |
|------|------|------|
| Flask | 3.0.0 | Web 应用框架 |
| Flask-SQLAlchemy | 3.1.1 | ORM 数据库操作 |
| Flask-Login | 0.6.3 | 用户认证与会话管理 |
| PyMySQL | 1.1.0 | MySQL 数据库驱动 |
| pandas | 2.1.4 | Excel 数据读取与处理 |
| openpyxl | 3.1.2 | Excel .xlsx 文件读写引擎 |
| Werkzeug | 3.0.1 | WSGI 工具库（密码哈希、文件安全） |
