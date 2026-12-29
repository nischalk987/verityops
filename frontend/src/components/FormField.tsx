import type { InputHTMLAttributes, ReactNode } from "react";

type FormFieldProps = {
  id: string;
  label: string;
  hint?: string;
  error?: string;
  children?: ReactNode;
} & Omit<InputHTMLAttributes<HTMLInputElement>, "id">;

export function FormField({ id, label, hint, error, children, ...inputProps }: FormFieldProps) {
  return (
    <div className="form-field">
      <label htmlFor={id}>{label}</label>
      {children ?? <input id={id} aria-invalid={Boolean(error)} aria-describedby={hint || error ? `${id}-description` : undefined} {...inputProps} />}
      {hint ? <small id={`${id}-description`}>{hint}</small> : null}
      {error ? <small id={`${id}-description`} className="form-field__error">{error}</small> : null}
    </div>
  );
}
