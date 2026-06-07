import Editor from '@monaco-editor/react'
import './CodeEditor.css'

interface CodeEditorProps {
  value: string
  onChange: (value: string) => void
  readOnly?: boolean
  saveStatus?: 'idle' | 'saving' | 'saved' | 'error'
}

export function CodeEditor({ value, onChange, readOnly = false, saveStatus = 'idle' }: CodeEditorProps) {
  const statusLabel =
    saveStatus === 'saving'
      ? 'Saving…'
      : saveStatus === 'saved'
        ? 'Saved'
        : saveStatus === 'error'
          ? 'Save failed'
          : ''

  return (
    <div className="code-editor">
      <div className="code-editor__header">
        <span>Python</span>
        {statusLabel && (
          <span className={`code-editor__status code-editor__status--${saveStatus}`}>
            {statusLabel}
          </span>
        )}
      </div>
      <Editor
        height="100%"
        defaultLanguage="python"
        value={value}
        onChange={(next) => onChange(next ?? '')}
        theme="vs-dark"
        options={{
          readOnly,
          minimap: { enabled: false },
          fontSize: 14,
          fontFamily: 'JetBrains Mono, Consolas, monospace',
          lineNumbers: 'on',
          scrollBeyondLastLine: false,
          automaticLayout: true,
          padding: { top: 12 },
        }}
      />
    </div>
  )
}