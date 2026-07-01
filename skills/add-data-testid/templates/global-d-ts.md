# types/global.d.ts data-testid 声明

在 `types/global.d.ts` 文件末尾（`declare global { ... }` 块**之外**）添加以下模块增强声明：

```typescript
/**
 * 为所有 HTML 和 Vue 组件元素扩展 data-testid 属性
 * 用于 UI 自动化测试元素定位
 */
declare module "vue" {
  interface HTMLAttributes {
    "data-testid"?: string;
  }
}
```

## 说明

- 必须放在 `declare global {}` 块**之外**，因为 `declare module "vue"` 是模块增强而非全局声明
- `"data-testid"` 使用引号包裹，因为属性名包含连字符 `-`，不是合法的 TypeScript 标识符
- 声明为可选属性（`?:`），避免强制所有 HTML 元素都必须设置
- 添加后所有 `.vue` 模板和 TSX 文件中可直接使用 `data-testid="..."` 或 `:data-testid="..."` 而不会触发类型错误
