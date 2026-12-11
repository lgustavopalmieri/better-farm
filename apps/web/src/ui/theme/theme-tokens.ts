export const palette = {
  deepForest: '#123D32',
  livingGreen: '#367B57',
  sage: '#A5BF78',
  harvestGold: '#D9A441',
  naturalIvory: '#F4F1E7',
  graphite: '#35443F',
} as const;

export interface ThemeTokens {
  primary: string;
  primaryHover: string;
  success: string;
  warning: string;
  link: string;
  linkHover: string;
  text: string;
  heading: string;
  bgBase: string;
  bgLayout: string;
  bgContainer: string;
  bgElevated: string;
  border: string;
  borderSecondary: string;
}

export const LIGHT_TOKENS: ThemeTokens = {
  primary: palette.livingGreen,
  primaryHover: '#2B6245',
  success: palette.sage,
  warning: palette.harvestGold,
  link: palette.livingGreen,
  linkHover: '#2B6245',
  text: palette.graphite,
  heading: palette.deepForest,
  bgBase: '#FFFFFF',
  bgLayout: palette.naturalIvory,
  bgContainer: '#FFFFFF',
  bgElevated: '#FFFFFF',
  border: '#E4DFD1',
  borderSecondary: '#EFEBE0',
};

export const DARK_TOKENS: ThemeTokens = {
  primary: '#4E9C72',
  primaryHover: '#62B288',
  success: palette.sage,
  warning: palette.harvestGold,
  link: '#86C7A3',
  linkHover: '#A1D6BB',
  text: '#E7E3D6',
  heading: palette.naturalIvory,
  bgBase: '#0E1A15',
  bgLayout: '#0E1A15',
  bgContainer: '#16241D',
  bgElevated: '#1C2E25',
  border: '#2B3D34',
  borderSecondary: '#22312A',
};
