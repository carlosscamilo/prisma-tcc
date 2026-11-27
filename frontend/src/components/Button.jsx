const variantes = {
  primary:
    'bg-primary text-white hover:bg-primary-700 focus:ring-primary-300 disabled:hover:bg-primary',
  secondary:
    'border border-slate-200 bg-white text-slate-700 hover:bg-slate-50 focus:ring-primary-100 disabled:hover:bg-white',
}

function Button({ children, variant = 'primary', fullWidth = true, className = '', ...props }) {
  return (
    <button
      className={`${fullWidth ? 'w-full' : ''} rounded-lg px-4 py-3 font-semibold transition focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-60 ${variantes[variant]} ${className}`}
      {...props}
    >
      {children}
    </button>
  )
}

export default Button
