# build/plugins.ts 集成配置

在 `build/plugins.ts` 中集成 `strip-testid` 插件：

## 1. 添加 import

```typescript
import { getVueStripTestIdOptions } from "./strip-testid";
```

## 2. 替换 vue() 调用

将原来的：
```typescript
vue(),
```

替换为：
```typescript
vue(getVueStripTestIdOptions()),
```

## 完整示例

```typescript
import { cdn } from "./cdn";
import vue from "@vitejs/plugin-vue";
import { viteBuildInfo } from "./info";
import svgLoader from "vite-svg-loader";
import Icons from "unplugin-icons/vite";
import type { PluginOption } from "vite";
import vueJsx from "@vitejs/plugin-vue-jsx";
import tailwindcss from "@tailwindcss/vite";
import { configCompressPlugin } from "./compress";
import removeNoMatch from "vite-plugin-router-warn";
import { visualizer } from "rollup-plugin-visualizer";
import removeConsole from "vite-plugin-remove-console";
import { codeInspectorPlugin } from "code-inspector-plugin";
import { vitePluginFakeServer } from "vite-plugin-fake-server";
import { getVueStripTestIdOptions } from "./strip-testid";  // ← 新增

export function getPluginsList(
  VITE_CDN: boolean,
  VITE_COMPRESSION: ViteCompression
): PluginOption[] {
  const lifecycle = process.env.npm_lifecycle_event;
  return [
    tailwindcss(),
    vue(getVueStripTestIdOptions()),  // ← 修改
    vueJsx(),
    // ... 其余插件不变
  ];
}
```

## 注意

- `getVueStripTestIdOptions()` 内部会判断 `process.env.NODE_ENV`，仅在生产环境启用剥离逻辑
- 开发环境（`pnpm dev`）下，`data-testid` 属性保持完整存在，不影响调试和测试
