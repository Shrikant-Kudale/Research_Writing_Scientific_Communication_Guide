"""Day 27 helper: plan slide timing and analyse rehearsal times."""
import statistics

PLAN = [("Problem and hook", 1.5), ("Gap and contribution", 1.5), ("Method", 2.5),
        ("Results", 3.0), ("Conclusion and next steps", 1.0)]
LIKELY_QUESTIONS = ["Why did you choose these baselines?", "How does it scale?", "What are the limitations?",
                    "Is the code available?", "How would this work on real data?"]


def schedule(plan, total=10.0):
    """Return start times and warn if the plan exceeds the slot (minus a 30 s buffer)."""
    clock, rows = 0.0, []
    for name, minutes in plan:
        rows.append((name, clock, clock + minutes))
        clock += minutes
    return rows, clock, clock <= total - 0.5


def analyse_rehearsals(times_min, target=10.0):
    """Summarise rehearsal times in minutes."""
    mean = statistics.mean(times_min)
    return {"runs": len(times_min), "mean": round(mean, 2),
            "stdev": round(statistics.stdev(times_min), 2) if len(times_min) > 1 else 0.0,
            "over_target": mean > target - 0.5}


def mmss(minutes):
    """Format decimal minutes as m:ss."""
    total = int(round(minutes * 60))
    return f"{total // 60}:{total % 60:02d}"


if __name__ == "__main__":
    rows, total, fits = schedule(PLAN)
    for name, start, end in rows:
        print(f"{mmss(start)} - {mmss(end)}  {name}")
    print(f"Total {mmss(total)} -> {'fits with buffer' if fits else 'too long, cut content'}")
    print(analyse_rehearsals([10.8, 10.2, 9.6]))
    print("Practice these questions:")
    for i, q in enumerate(LIKELY_QUESTIONS, start=1):
        print(f"  {i}. {q}")
