import type { ThemeConfig } from 'antd';

/**
 * Global design tokens for better-farm.
 *
 * Per the Ant Design guidance, overrides live at the token layer first
 * (global tokens -> component tokens -> classNames/styles), never as broad
 * global `.ant-*` selector overrides. A single root ConfigProvider applies it.
 */
export const theme: ThemeConfig = {
  token: {
    colorPrimary: '#2e7d32',
    colorLink: '#2e7d32',
    borderRadius: 8,
    fontSize: 16,
  },
};
