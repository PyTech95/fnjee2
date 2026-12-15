import FormulaChartList from "@/components/site/FormulaChartList";

export default function StudentFormulaCharts() {
  return (
    <div data-testid="student-formula-charts" className="space-y-6">
      <div>
        <h1 className="font-display font-bold text-3xl tracking-tight">Formula charts</h1>
        <p className="text-muted-foreground mt-1">One sheet per chapter. Open it, save it or print it — free.</p>
      </div>
      <FormulaChartList compact />
    </div>
  );
}
