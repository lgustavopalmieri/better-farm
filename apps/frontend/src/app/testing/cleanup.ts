const DARK_LINK_ID = 'bf-theme-dark';

export function resetPersistedState(): void {
  localStorage.clear();
  document.getElementById(DARK_LINK_ID)?.remove();
  document.documentElement.classList.remove('dark');
}
