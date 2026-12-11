import { useId } from 'react';
import { Form, Input, type InputProps, type InputRef } from 'antd';
import { useController, type Control, type FieldValues, type Path } from 'react-hook-form';

export interface TextInputFieldProps<TFieldValues extends FieldValues> extends Omit<
  InputProps,
  | 'id'
  | 'name'
  | 'value'
  | 'defaultValue'
  | 'onChange'
  | 'onBlur'
  | 'ref'
  | 'required'
  | 'aria-describedby'
  | 'aria-invalid'
  | 'aria-required'
> {
  name: Path<TFieldValues>;
  control: Control<TFieldValues>;
  label: string;
  required?: boolean;
}

export function TextInputField<TFieldValues extends FieldValues>({
  name,
  control,
  label,
  required,
  ...inputProps
}: TextInputFieldProps<TFieldValues>) {
  const { field, fieldState } = useController({ name, control });
  const id = useId();
  const errorId = `${id}-error`;
  const error = fieldState.error?.message;

  return (
    <Form.Item
      layout="vertical"
      style={{ marginBottom: 0 }}
      label={label}
      required={required}
      htmlFor={id}
      validateStatus={error ? 'error' : ''}
      help={
        error ? (
          <span id={errorId} role="alert">
            {error}
          </span>
        ) : undefined
      }
    >
      <Input
        {...inputProps}
        {...field}
        value={field.value ?? ''}
        ref={(instance: InputRef | null) => {
          field.ref(instance?.input ?? null);
        }}
        id={id}
        aria-describedby={error ? errorId : undefined}
        aria-invalid={error ? true : undefined}
        aria-required={required ? true : undefined}
      />
    </Form.Item>
  );
}
