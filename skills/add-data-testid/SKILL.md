---
name: add-data-testid
description: 在基于 Vue3 + Element Plus + Vite (如 pure-admin-thin) 的项目中添加 data-testid 规范属性，用于 Playwright UI 自动化测试定位。
---

# add-data-testid

为 UI 组件添加 `data-testid` 属性的完整工作流。**核心产出：一份完整的交互元素定位对照表**，作为测试人员编写脚本时的唯一元素参考。

## 核心规范

命名格式（5段式）：

```
{模块}_{页面}_{区域}_{元素类型}_{操作/字段}
```

| 段 | 说明 |
|---|---|
| **模块** | 路由一级路径，全小写下划线 |
| **页面** | 路由二级路径或语义名 |
| **区域** | 功能区域（search/toolbar/table/dialog/drawer 等） |
| **元素类型** | UI 组件语义类型（input/btn/select/switch 等），见 `references/element-mapping.md` |
| **操作/字段** | 动作用动词（add/edit/search/confirm），字段用模型字段名（name/price/status） |

详细命名规范指南见 `references/naming-conventions.md`。
组件类型完整映射见 `references/element-mapping.md`。
data-testid 对照表模板见 `references/testid-reference.md`（复制并填写生成项目实际文档）。

## 关键规则

1. **只写在交互组件上** — `data-testid` 只放在 `<el-input>`、`<el-button>`、`<el-select>`、`<el-table>` 等 Element Plus 组件上，**绝不**放在 `<div>`、`<el-form>`、`<el-form-item>`、`<el-card>` 等容器元素上
2. **表格行内用动态 ID** — 使用 `:data-testid="\`product_list_table_btn_edit_${row.id}\`"` 模板字符串
3. **对话框确认/取消统一命名** — 永远是 `btn_confirm` / `btn_cancel`，不随按钮文本变化
4. **按钮动作词固定** — `btn_search`, `btn_reset`, `btn_add`, `btn_edit`, `btn_delete`, `btn_detail`, `btn_export`, `btn_confirm`, `btn_cancel`
5. **侧边栏菜单使用辅助函数** — `SidebarItem.vue` 中的 `getMenuTestId(routePath)` 自动生成 `sidebar_menu_{path}` 格式
6. **新模块首字母全小写** — 如 `refund` 而非 `Refund`，使用下划线分隔

## 工作流

### 工作流 A：给已有页面加 data-testid

1. 确定页面所属的 `{模块}_{页面}`（如 `product_list`）
2. 枚举页面中所有交互式 Element Plus 组件
3. 按命名规范逐一添加 `data-testid`
4. **输出：在 `docs/` 下生成/更新 `{module}-{page}-testid-reference.md` 交互元素定位对照表**（参照 `references/testid-reference.md` 模板格式），包含区域→元素→data-testid 三列映射，作为测试脚本的元素定位说明书

### 工作流 B：创建新页面全流程

1. 新建 Vue 页面组件，添加所有交互元素的 `data-testid`
2. 确认 `types/global.d.ts` 中包含 `data-testid` 的类型声明（见 `templates/global-d-ts.md`）
3. 配置生产剥离插件（见 `templates/strip-testid.ts` 和 `templates/plugins-ts.md`）
4. **输出：在 `docs/` 下新建 `{module}-{page}-testid-reference.md` 交互元素定位对照表**，交付给测试团队

### 补充工作流 C：完整项目初始接入

1. 添加 `types/global.d.ts` 的类型声明
2. 配置 `build/strip-testid.ts` 生产剥离插件
3. 遍历所有页面按工作流 A 添加 data-testid
4. **输出：`docs/` 下包含所有页面的交互元素定位对照表集合**，作为全项目的元素定位说明书

## 交付物格式

每份 `{module}-{page}-testid-reference.md` 包含三列对照表：

| 区域 | 页面元素（中文描述） | data-testid |
|---|---|---|
| search | 商品名称输入框 | `product_list_search_input_name` |
| search | 搜索按钮 | `product_list_search_btn_search` |
| table | 编辑按钮 | `product_list_table_btn_edit_{id}` |
| ... | ... | ... |

此文件是测试脚本开发的唯一元素参考，测试人员据此编写 `page.getByTestId()` 调用。每次新增或修改 data-testid 后须同步更新此表。

## 生产剥离配置

`build/strip-testid.ts` 提供了完整的 Vue 编译器 `nodeTransforms` 实现，通过 AST 层面过滤在**生产构建时全量移除** `data-testid`，零运行时开销。

## 验证

1. `pnpm typecheck` — 确保无类型错误
2. `pnpm dev` — 打开浏览器检查 Elements 面板确认 `data-testid` 出现在对应 DOM 上
3. `NODE_ENV=production pnpm build` — 构建产物中不应包含任何 `data-testid` 属性
