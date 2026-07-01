/**
 * 生产环境编译时移除 data-testid 属性
 *
 * 对标 React 生态的 babel-plugin-react-remove-properties
 * 原理：通过 Vue 编译器的 nodeTransforms 在 AST 层面移除属性节点
 * 效果：data-testid 不会出现在生产环境的 JS bundle 中，零运行时开销
 *
 * 使用方式（在 build/plugins.ts 中）：
 *   import { getVueStripTestIdOptions } from "./strip-testid";
 *   vue(getVueStripTestIdOptions())
 */

/** Vue 编译器 AST 节点类型常量 */
const ELEMENT_NODE = 1;
const ATTRIBUTE_NODE = 6;
const DIRECTIVE_NODE = 7;

/** 目标属性名 */
const TARGET_ATTR = "data-testid";

/**
 * nodeTransform：遍历模板 AST 节点，移除 data-testid 属性
 * - 静态属性 data-testid="xxx" → ATTRIBUTE 节点 (type=6)
 * - 动态绑定 :data-testid="xxx" → DIRECTIVE 节点 (type=7, name="bind")
 */
function stripDataTestId(node: any) {
  if (node.type === ELEMENT_NODE) {
    node.props = node.props.filter((prop: any) => {
      if (prop.type === ATTRIBUTE_NODE && prop.name === TARGET_ATTR) {
        return false;
      }
      if (
        prop.type === DIRECTIVE_NODE &&
        prop.arg?.content === TARGET_ATTR
      ) {
        return false;
      }
      return true;
    });
  }
}

/**
 * 返回 @vitejs/plugin-vue 的配置选项
 * 仅在生产环境启用，开发环境返回空对象（不影响调试）
 */
export function getVueStripTestIdOptions(): Record<string, any> {
  if (process.env.NODE_ENV !== "production") return {};
  return {
    template: {
      compilerOptions: {
        nodeTransforms: [stripDataTestId]
      }
    }
  };
}
