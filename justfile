generate-load modules="2000":
    python3 agentops/scripts/generate-load.py {{modules}}

load-stats:
    @echo "Source files:"
    @find apps/web/src/benchmark -name '*.ts' | wc -l
    @echo "Source lines:"
    @find apps/web/src/benchmark -name '*.ts' -print0 | xargs -0 wc -l | tail -1
    @echo "Disk utilization:"
    @du -sh apps/web/src/benchmark

benchmark-typecheck:
    mkdir -p agentops/benchmarks
    bash -o pipefail -c '/usr/bin/time -v pnpm exec tsc -p apps/web/tsconfig.json --noEmit --extendedDiagnostics 2>&1 | tee agentops/benchmarks/baseline-typecheck.log'