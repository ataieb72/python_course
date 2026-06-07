import { useCallback, useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { Breadcrumb } from '../components/Breadcrumb'
import { CodeEditor } from '../components/Editor/CodeEditor'
import { HintPanel } from '../components/Exercise/HintPanel'
import { InstructionPanel } from '../components/Exercise/InstructionPanel'
import { OutputPanel } from '../components/Exercise/OutputPanel'
import { ResultBanner } from '../components/Exercise/ResultBanner'
import { Toolbar } from '../components/Exercise/Toolbar'
import { useAutoSave } from '../hooks/useAutoSave'
import { useCheck } from '../hooks/useCheck'
import { useExecute } from '../hooks/useExecute'
import { useExercise, useExerciseNavigation } from '../hooks/useExercise'
import './ExercisePage.css'

function ExerciseSkeleton() {
  return (
    <div className="exercise-skeleton" aria-busy="true">
      <div className="skeleton-block" style={{ width: '40%' }} />
      <div className="skeleton-block tall" />
      <div className="skeleton-block tall" />
    </div>
  )
}

export function ExercisePage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { data, isLoading, error } = useExercise(id)
  const { data: navigation } = useExerciseNavigation(id)
  const [code, setCode] = useState('')
  const [hasFailedCheck, setHasFailedCheck] = useState(false)
  const [hintOpen, setHintOpen] = useState(false)
  const [hintLevel, setHintLevel] = useState(0)
  const { status: saveStatus, flush } = useAutoSave(id, code)
  const { execute, isRunning, result: runResult, reset: resetRun } = useExecute()
  const { check, isChecking, result: checkResult, reset: resetCheck } = useCheck()

  const busy = isRunning || isChecking
  const hints = data?.hints ?? []
  const hintAvailable = hasFailedCheck && hints.length > 0

  useEffect(() => {
    if (data) {
      setCode(data.saved_code || data.starter_code)
      setHasFailedCheck(false)
      setHintOpen(false)
      setHintLevel(0)
    }
  }, [data?.id, data?.saved_code, data?.starter_code])

  useEffect(() => {
    if (checkResult?.passed === false) {
      setHasFailedCheck(true)
    }
    if (checkResult?.passed === true) {
      setHasFailedCheck(false)
      setHintOpen(false)
      setHintLevel(0)
    }
  }, [checkResult])

  const handleReset = useCallback(() => {
    if (!data) return
    const confirmed = window.confirm('Reset your code to the starter template?')
    if (confirmed) {
      setCode(data.starter_code)
      resetRun()
      resetCheck()
      setHasFailedCheck(false)
      setHintOpen(false)
      setHintLevel(0)
    }
  }, [data, resetCheck, resetRun])

  const handleRun = useCallback(async () => {
    if (!id || busy) return
    resetCheck()
    setHasFailedCheck(false)
    setHintOpen(false)
    setHintLevel(0)
    await execute(id, code)
  }, [busy, code, execute, id, resetCheck])

  const handleCheck = useCallback(async () => {
    if (!id || busy) return
    resetRun()
    await check(id, code)
  }, [busy, check, code, id, resetRun])

  const handleHint = useCallback(() => {
    if (!hintAvailable) return
    if (hintLevel === 0) {
      setHintLevel(1)
      setHintOpen(true)
      return
    }
    setHintOpen((value) => !value)
  }, [hintAvailable, hintLevel])

  const handleRevealNextHint = useCallback(() => {
    if (hintLevel < hints.length) {
      setHintLevel((level) => level + 1)
      setHintOpen(true)
    }
  }, [hintLevel, hints.length])

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (!(event.ctrlKey || event.metaKey) || event.key !== 'Enter') return
      event.preventDefault()
      if (event.shiftKey) {
        void handleCheck()
      } else {
        void handleRun()
      }
    }

    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [handleCheck, handleRun])

  const navigateExercise = useCallback(
    async (targetId: string | null | undefined) => {
      if (!targetId) return
      await flush()
      navigate(`/exercise/${targetId}`)
    },
    [flush, navigate],
  )

  if (isLoading) {
    return (
      <div className="exercise-page">
        <ExerciseSkeleton />
      </div>
    )
  }

  if (error || !data) {
    return (
      <div className="exercise-error">
        <h1>Exercise not found</h1>
        <p>We couldn&apos;t load exercise {id}.</p>
        <Link className="btn btn-primary" to="/course">
          Browse course
        </Link>
      </div>
    )
  }

  return (
    <div className="exercise-page">
      <Breadcrumb
        chapterId={data.chapter_id}
        exerciseId={data.id}
        exerciseTitle={data.title}
      />

      <div className="exercise-workspace">
        <div className="exercise-workspace__instructions">
          <InstructionPanel
            exerciseId={data.id}
            chapterId={data.chapter_id}
            title={data.title}
            promptMd={data.prompt_md}
          />
          {(hintOpen || hintLevel > 0) && (
            <HintPanel
              hints={hints}
              revealedLevel={hintLevel}
              open={hintOpen}
              onToggle={handleHint}
              onRevealNext={handleRevealNextHint}
            />
          )}
        </div>

        <div className="exercise-workspace__editor">
          <CodeEditor
            value={code}
            onChange={setCode}
            readOnly={busy}
            saveStatus={saveStatus}
          />
        </div>

        <div className="exercise-workspace__toolbar">
          <Toolbar
            onRun={() => void handleRun()}
            onCheck={() => void handleCheck()}
            onReset={handleReset}
            onHint={handleHint}
            onPrev={() => navigateExercise(navigation?.previous_id)}
            onNext={() => navigateExercise(navigation?.next_id)}
            hasPrev={Boolean(navigation?.previous_id)}
            hasNext={Boolean(navigation?.next_id)}
            runLoading={isRunning}
            checkLoading={isChecking}
            hintDisabled={!hintAvailable}
          />
        </div>

        <div className="exercise-workspace__result">
          <ResultBanner result={checkResult} />
        </div>

        <div className="exercise-workspace__output">
          <OutputPanel
            stdout={runResult?.stdout}
            stderr={runResult?.stderr}
            durationMs={runResult?.duration_ms}
            isRunning={isRunning}
          />
        </div>
      </div>
    </div>
  )
}