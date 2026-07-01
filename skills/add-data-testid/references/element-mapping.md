# data-testid 元素类型映射指南

## 映射原则

- `data-testid` 的 `elementType` 段优先使用组件语义名，而非 HTML 标签名
- 组件无精确映射时，选择最接近的通用类型（`input`、`btn`、`select`），不发明新词
- 同一类组件在全项目中保持一致的 `elementType` 映射
- 纯展示元素用 `info`，交互元素用其组件语义名

## Element Plus 完整映射表

| Element Plus 组件 | elementType | 说明 |
|---|---|---|
| `<el-input>` | `input` | 文本输入框 |
| `<el-input type="textarea">` | `textarea` | 多行文本 |
| `<el-input-number>` | `input` | 数字输入框（不区分 text/number） |
| `<el-input>` (password) | `input` | 密码输入框（仍用 input） |
| `<el-autocomplete>` | `autocomplete` | 自动补全输入 |
| `<el-select>` | `select` | 下拉选择器 |
| `<el-cascader>` | `cascader` | 级联选择器 |
| `<el-tree-select>` | `tree-select` | 树形选择 |
| `<el-button>` | `btn` | 按钮 |
| `<el-switch>` | `switch` | 开关 |
| `<el-radio>` / `<el-radio-group>` | `radio` | 单选框/单选组 |
| `<el-checkbox>` / `<el-checkbox-group>` | `checkbox` | 复选框/复选组 |
| `<el-date-picker>` | `datepicker` | 日期选择器 |
| `<el-time-picker>` | `timepicker` | 时间选择器 |
| `<el-rate>` | `rate` | 评分 |
| `<el-slider>` | `slider` | 滑块 |
| `<el-color-picker>` | `colorpicker` | 颜色选择器 |
| `<el-tab-pane>` | `tab` | 标签页 |
| `<el-table>` | `table` | 表格 |
| `<el-tree>` | `tree` | 树形控件 |
| `<el-pagination>` | `pagination` | 分页 |
| `<el-drawer>` | `drawer` | 抽屉容器 |
| `<el-dialog>` | `dialog` | 对话框容器（表单内的 dialog 用 dialog 区域，容器本身不加 testid） |
| `<el-upload>` | `upload` | 上传组件 |
| `<el-transfer>` | `transfer` | 穿梭框 |
| `<el-dropdown>` | `dropdown` | 下拉菜单 |
| `<el-dropdown-item>` | `dropdown` | 下拉菜单项 |
| `<el-popconfirm>` | `popconfirm` | 气泡确认框（内容区域用 info，按钮用 btn） |
| `<el-tooltip>` | — | 纯展示，不加 testid |
| `<el-tag>` | `info` | 标签（信息展示） |
| `<el-image>` | `image` | 图片 |
| `<el-link>` | `link` | 文字链接 |
| `<el-badge>` | — | 纯展示，不加 testid |
| `<el-progress>` | — | 纯展示，不加 testid |
| `<el-collapse>` | `collapse` | 折叠面板 |
| `<el-steps>` | `steps` | 步骤条 |
| `<el-descriptions>` | — | 容器元素，不加 testid，内部的 `<span>` 加 `info` |
| `<el-form>` / `<el-form-item>` | — | 容器元素，**不加 testid** |
| `<el-card>` | — | 容器元素，**不加 testid**（仪表盘统计卡片本身除外） |
| `<el-col>` / `<el-row>` | — | 布局元素，**不加 testid** |
| `<el-space>` | — | 布局元素，**不加 testid** |
| `<span>`（纯展示） | `info` | 文本信息展示 |
| `<p>` / `<div>`（纯展示） | — | **不加 testid**，超出范围 |
| `<el-menu-item>` | — | 侧边栏专用，使用 `sidebar_menu_` 前缀 |
| `<el-sub-menu>` | — | 侧边栏专用，使用 `sidebar_menu_` 前缀 |

## HTML 原生元素

| 原生元素 | elementType | 说明 |
|---|---|---|
| `<input>` | `input` | 原生输入框（极少用，通常已封装为 el-input） |
| `<button>` | `btn` | 原生按钮（极少用） |
| `<select>` | `select` | 原生选择（极少用） |
| `<textarea>` | `textarea` | 原生多行输入（极少用） |
| `<span>`（信息展示） | `info` | 显示文本内容 |
| `<img>` | `image` | 图片 |

## 列表/表格行内操作

表格行内按钮的 `elementType` 仍用 `btn`，通过 `action` 段区分：

```
product_list_table_btn_edit_42    ← 编辑（action=edit）
product_list_table_btn_delete_42  ← 删除（action=delete）
```

行内 `<el-switch>` 用 `switch`，行内 `<el-tag>` 用 `info`。
