from flask import Flask, render_template, request, make_response
import csv
import io
from datetime import datetime


app = Flask(__name__)


@app.route("/")
def index():
    """Render main digit span test page."""
    return render_template("index.html")


@app.route("/export", methods=["POST"])
def export_csv():
    """
    Receive trial data as JSON and return a CSV file download.

    Expected JSON body:
    {
        "trials": [
            {
                "trial_id": int,
                "digit_sequence": "3-8-2",
                "correct": bool,
                "response_time_ms": int | null
            },
            ...
        ]
    }
    """
    data = request.get_json(silent=True) or {}
    trials = data.get("trials", [])

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(
        [
            "trial_id",
            "round_index",
            "digit_sequence",
            "sequence_length",
            "correct",
            "response_time_ms",
            "first_click_latency_ms",
            "inter_click_intervals_ms",
        ]
    )

    for t in trials:
        intervals = t.get("inter_click_intervals_ms") or []
        intervals_str = ";".join(str(int(x)) for x in intervals)
        writer.writerow(
            [
                t.get("trial_id"),
                t.get("round_index"),
                t.get("digit_sequence"),
                t.get("sequence_length"),
                str(bool(t.get("correct"))).lower(),
                ""
                if t.get("response_time_ms") is None
                else int(t.get("response_time_ms")),
                ""
                if t.get("first_click_latency_ms") is None
                else int(t.get("first_click_latency_ms")),
                intervals_str,
            ]
        )

    csv_content = output.getvalue()
    output.close()

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    filename = f"digit_span_trials_{timestamp}.csv"

    response = make_response(csv_content)
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    response.headers["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


if __name__ == "__main__":
    app.run(debug=True)