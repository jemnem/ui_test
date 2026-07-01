# data-testid 命名规范指南

## 标准格式

```
{模块}_{页面}_{区域}_{元素类型}_{操作/字段}
```

所有部分均为小写字母，下划线分隔。不允许驼峰、中划线或空格。

## 各段选取原则

### 模块 — Module

使用路由一级路径，全小写、下划线。多词时用 `_` 连接。

| 示例路由 | 模块名 |
|---|---|
| `/product/list` | `product` |
| `/order-manage/list` | `order_manage` |
| `/crm/customer` | `crm` |

### 页面 — Page

使用路由二级路径或语义名。

| 页面类型 | 推荐名 |
|---|---|
| 列表页 | `list` |
| 详情页 | `detail` |
| 编辑页 | `edit` |
| 新增页 | `create` |
| 分类管理 | `category` |
| 品牌管理 | `brand` |
| 会员等级 | `level` |
| 售后/退款 | `refund` |
| 仪表盘/首页 | `dashboard` 或 `welcome` |
| 登录页 | `login`（模块段省略，直接用 `login_` 开头） |

### 区域 — Section

按功能区域划分，一个页面内**每个区域只出现一次**。

| 区域名 | 适用场景 | 典型元素 |
|---|---|---|
| `search` | 顶部搜索/筛选栏 | input, select, btn |
| `toolbar` | 列表上方操作按钮区 | btn |
| `table` | 数据表格（含行内操作） | switch, btn |
| `dialog` | 弹窗表单 | input, select, btn |
| `drawer` | 抽屉详情面板 | info, input, table, btn |
| `card` | 仪表盘统计卡片 | — |
| `chart` | 仪表盘图表容器 | — |
| `tabs` | 标签页 | tab |
| `ship` | 发货弹窗（独立于 dialog 的特殊场景） | btn, input |
| `login` | 登录页（替代 module+page） | input, btn |

### 元素类型 — ElementType

参考 `element-mapping.md` 完整映射表。核心原则：

- 交互元素用组件语义类型（`btn`, `select`, `switch`）
- 信息展示用 `info`（无论底层的 `<span>` 或 `<el-tag>`）
- 容器元素**不加** data-testid

### 操作/字段 — Action/Field

**操作用词（末尾段为动词时）：**

| 操作 | 适用按钮 |
|---|---|
| `search` | 搜索/查询 |
| `reset` | 重置/清空 |
| `add` | 新增/添加 |
| `edit` | 编辑/修改 |
| `delete` | 删除/移除 |
| `batch_delete` | 批量删除 |
| `detail` | 查看详情 |
| `export` | 导出/下载 |
| `import` | 导入/上传 |
| `expand` | 展开/折叠 |
| `collapse` | 收起 |
| `submit` | 提交（仅登录页） |
| `confirm` | 对话框确认/提交/保存 |
| `cancel` | 对话框取消/关闭 |
| `close` | 关闭抽屉/面板 |
| `approve` | 审核通过/批准 |
| `reject` | 审核拒绝/驳回 |
| `add_child` | 新增子分类/子项 |

**字段名（末尾段为字段时）：**

使用数据模型中的字段名，全小写、下划线：

```
name, price, stock, sku, sort, status, email, phone, gender,
order_no, shipping_no, remark, description, nickname, points,
balance, discount, min_points, category_id, brand_id
```

## 命名原则

1. **一致性** — 同一类组件在全项目中命名模式一致，如所有搜索按钮都是 `{module}_{page}_search_btn_search`
2. **可读性** — `customer_list_search_input_name` 一目了然是"客户列表的搜索区域的姓名字段输入框"
3. **唯一性** — 同一页面内不重复，测试脚本可精确定位
4. **简洁性** — 避免冗余：`product_list_page_search_input_name` 中的 `page` 多余（已无其他含义）
5. **抽象层级统一** — 不混合业务字段名和 UI 描述，如 `order_list_search_datepicker_range` 而非 `order_list_search_datepicker_order_create_time`（字段语义属于测试脚本层）

## 特殊场景

### 侧边栏

不使用标准 5 段式，使用专用格式：

```
sidebar_menu_{路由路径段}
```

由 `getMenuTestId()` 函数将路由路径 `/product/list` 转换为 `sidebar_menu_product_list`。

### 登录页

模块+页面合并为 `login`：

```
login_input_username
login_input_password
login_btn_submit
```

### 表格行内动态 ID

行内操作按钮需携带数据行主键 ID，使用模板字符串：

```
{标准前缀}_{action}_{id}
```

`prefix` 到 `action` 与静态元素一致，ID 段作为后缀以区分不同行。

### 条件性渲染的元素

如果按钮仅在特定状态下渲染（如只有待发货订单显示"发货"按钮），按实际渲染即可，测试脚本通过 `visible` 断言做测试覆盖。
