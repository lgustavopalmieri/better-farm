export function flattenKeys(obj: object, prefix = ''): string[] {
  return Object.entries(obj).flatMap(([key, value]) => {
    const fullKey = prefix ? `${prefix}.${key}` : key;
    return typeof value === 'object' && value !== null
      ? flattenKeys(value as object, fullKey)
      : [fullKey];
  });
}

export function findEmptyValues(obj: object, prefix = ''): string[] {
  return Object.entries(obj).flatMap(([key, value]) => {
    const fullKey = prefix ? `${prefix}.${key}` : key;
    if (typeof value === 'object' && value !== null)
      return findEmptyValues(value as object, fullKey);
    if (typeof value === 'string' && value.trim() === '') return [fullKey];
    return [];
  });
}
