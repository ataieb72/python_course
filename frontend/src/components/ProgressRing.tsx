import './ProgressRing.css'

interface ProgressRingProps {
  percent: number
  size?: 'sm' | 'md' | 'lg'
  label?: string
}

const SIZES = { sm: 64, md: 96, lg: 120 }

export function ProgressRing({ percent, size = 'md', label }: ProgressRingProps) {
  const dimension = SIZES[size]
  const stroke = 8
  const radius = (dimension - stroke) / 2
  const circumference = 2 * Math.PI * radius
  const offset = circumference - (percent / 100) * circumference

  return (
    <div className={`progress-ring progress-ring--${size}`} role="img" aria-label={label ?? `${percent}% complete`}>
      <svg width={dimension} height={dimension}>
        <circle
          className="progress-ring-track"
          cx={dimension / 2}
          cy={dimension / 2}
          r={radius}
          strokeWidth={stroke}
        />
        <circle
          className="progress-ring-fill"
          cx={dimension / 2}
          cy={dimension / 2}
          r={radius}
          strokeWidth={stroke}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
        />
      </svg>
      <span className="progress-ring-label">{percent}%</span>
    </div>
  )
}