import { Eye, EyeOff } from 'lucide-react'
import { useId, useState } from 'react'

function FormField({ label, type = 'text', error, ...inputProps }) {
  const id = useId()
  const [showPassword, setShowPassword] = useState(false)
  const isPassword = type === 'password'

  return (
    <div>
      <label htmlFor={id} className="mb-1 block text-sm font-medium text-slate-700 sm:mb-1.5">
        {label}
        {inputProps.required && <span className="ml-0.5 text-red-500" aria-hidden="true">*</span>}
      </label>
      <div className="relative">
        <input
          id={id}
          type={isPassword && showPassword ? 'text' : type}
          aria-invalid={Boolean(error)}
          className={`w-full rounded-lg border bg-white px-2.5 py-2 text-slate-900 sm:px-4 sm:py-2.5 placeholder:text-slate-400 outline-none transition focus:ring-2 ${
            error
              ? 'border-red-400 focus:border-red-500 focus:ring-red-100'
              : 'border-slate-300 focus:border-primary focus:ring-primary-100'
          } ${isPassword ? 'pr-8 sm:pr-11' : ''}`}
          {...inputProps}
        />
        {isPassword && (
          <button
            type="button"
            onClick={() => setShowPassword((v) => !v)}
            className="absolute inset-y-0 right-0 flex items-center px-1.5 text-slate-400 sm:px-3 hover:text-slate-600"
            aria-label={showPassword ? 'Ocultar senha' : 'Mostrar senha'}
          >
            {showPassword ? <EyeOff className="size-5" /> : <Eye className="size-5" />}
          </button>
        )}
      </div>
      {error && <p className="mt-1 text-sm text-red-600">{error}</p>}
    </div>
  )
}

export default FormField
