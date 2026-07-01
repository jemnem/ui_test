# ${Module}_${Page} data-testid 对照表（模板）

## 用途

此文件为 **模板文件**，仅为格式参考。如果你要记录本项目实际 data-testid 对照表，请复制此文件到 `docs/` 目录，按实际组件逐一填写。

## 格式规范

| 区域 | 元素 | data-testid |
|---|---|---|
| `search` | 输入框/选择器等 | `{module}_{page}_search_{elementType}_{field}` |
| `search` | 搜索按钮 | `{module}_{page}_search_btn_search` |
| `search` | 重置按钮 | `{module}_{page}_search_btn_reset` |
| `toolbar` | 新增/添加 | `{module}_{page}_toolbar_btn_add` |
| `toolbar` | 批量操作 | `{module}_{page}_toolbar_btn_{action}` |
| `toolbar` | 导出 | `{module}_{page}_toolbar_btn_export` |
| `table` | 行内开关 | `{module}_{page}_table_switch_status_{id}` |
| `table` | 行内操作按钮 | `{module}_{page}_table_btn_{action}_{id}` |
| `dialog` | 表单输入框 | `{module}_{page}_dialog_{elementType}_{field}` |
| `dialog` | 确认按钮 | `{module}_{page}_dialog_btn_confirm` |
| `dialog` | 取消按钮 | `{module}_{page}_dialog_btn_cancel` |
| `drawer` | 抽屉容器 | `{module}_{page}_drawer` |
| `drawer` | 信息展示 | `{module}_{page}_drawer_info_{field}` |
| `drawer` | 表格 | `{module}_{page}_drawer_table_{name}` |
| `drawer` | 输入框 | `{module}_{page}_drawer_{elementType}_{field}` |
| `drawer` | 关闭按钮 | `{module}_{page}_drawer_btn_close` |
| `card` | 统计卡片 | `dashboard_card_{key}` |
| `chart` | 图表容器 | `dashboard_chart_{name}` |
| `tabs` | 标签页 | `{module}_{page}_tabs_tab_{label}` |

## 完整示例：product_list

| 区域 | 元素 | data-testid |
|---|---|---|
| search | 商品名称输入框 | `product_list_search_input_name` |
| search | 分类筛选 | `product_list_search_select_category` |
| search | 搜索按钮 | `product_list_search_btn_search` |
| search | 重置按钮 | `product_list_search_btn_reset` |
| toolbar | 新增商品 | `product_list_toolbar_btn_add` |
| toolbar | 批量删除 | `product_list_toolbar_btn_batch_delete` |
| table | 状态开关 | `product_list_table_switch_status_{id}` |
| table | 编辑 | `product_list_table_btn_edit_{id}` |
| table | 删除 | `product_list_table_btn_delete_{id}` |
| dialog | 商品名称 | `product_list_dialog_input_name` |
| dialog | 价格 | `product_list_dialog_input_price` |
| dialog | 确认 | `product_list_dialog_btn_confirm` |
| dialog | 取消 | `product_list_dialog_btn_cancel` |

## 侧边栏

| 菜单项 | data-testid |
|---|---|
| 一级菜单 | `sidebar_menu_{path}` |
| 子菜单项 | `sidebar_menu_{path}_{subpath}` |
| 父级菜单 | `sidebar_menu_{module}` |

## 登录页

| 元素 | data-testid |
|---|---|
| 用户名输入框 | `login_input_username` |
| 密码输入框 | `login_input_password` |
| 登录按钮 | `login_btn_submit` |
