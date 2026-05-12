
import pandas as pd
import matplotlib.pyplot as plt

from jinja2 import Template

from dqguardian.utils.logger import log


# -----------------------------------
# Rules Summary
# -----------------------------------

def rules_summary(results):

    summary_df = pd.DataFrame([

        {
            "rule": r["rule_name"],
            "failed": r["failed_count"],
            "failure_rate":
                round(
                    r["failure_rate"] * 100,
                    2
                ),
            "severity": r["severity"]
        }

        for r in results

    ])

    summary_df["status"] = (
        summary_df["failure_rate"]
        .apply(
            lambda x:
            "FAIL" if x > 5
            else "PASS"
        )
    )

    summary_df["severity_flag"] = (
        summary_df["severity"]
        .apply(
            lambda x:
            "🔴" if x == "high"
            else "🟡" if x == "medium"
            else "🟢"
        )
    )

    return summary_df


# -----------------------------------
# Executive Summary
# -----------------------------------

def executive_summary(summary_df):

    total_rules = len(summary_df)

    failed_rules = len(
        summary_df[
            summary_df["status"] == "FAIL"
        ]
    )

    critical_issues = len(
        summary_df[
            summary_df["severity"] == "high"
        ]
    )

    pass_rate = round(
        (
            total_rules - failed_rules
        )
        /
        total_rules
        * 100,
        2
    )

    return {

        "total_rules": total_rules,

        "failed_rules": failed_rules,

        "critical_issues": critical_issues,

        "pass_rate": pass_rate
    }


# -----------------------------------
# Failure Chart
# -----------------------------------

def plot_failures(summary_df):

    plt.figure(figsize=(8,5))

    plt.bar(
        summary_df["rule"],
        summary_df["failure_rate"]
    )

    plt.xticks(rotation=20)

    plt.title("Failure Rate by Rule")

    plt.xlabel("Rules")

    plt.ylabel("Failure %")

    plt.tight_layout()

    plt.savefig(
        "reports/failure_chart.png"
    )

    log("Failure chart saved")


# -----------------------------------
# HTML Report
# -----------------------------------

def generate_html_report(
    summary_df,
    exec_summary,
    drift_df
):

    html_template = """

    <!DOCTYPE html>

    <html>

    <head>

        <title>DQGuardian Report</title>

        <style>

            body {
                font-family: Arial;
                margin: 40px;
            }

            h1 {
                color: #2c3e50;
            }

            table {
                border-collapse: collapse;
                width: 90%;
            }

            th, td {
                border: 1px solid #ccc;
                padding: 10px;
                text-align: center;
            }

            th {
                background-color: #f4f4f4;
            }

            .FAIL {
                color: red;
                font-weight: bold;
            }

            .PASS {
                color: green;
                font-weight: bold;
            }

        </style>

    </head>

    <body>

        <h1>📊 DQGuardian Report</h1>

        <h2>Executive Summary</h2>

        <p>Total Rules:
        {{ total_rules }}</p>

        <p>Failed Rules:
        {{ failed_rules }}</p>

        <p>Critical Issues:
        {{ critical_issues }}</p>

        <p>Pass Rate:
        {{ pass_rate }}%</p>

        <h2>Rule Summary</h2>

        {{ rule_table }}

        <h2>Failure Chart</h2>

        <img src="failure_chart.png"
        width="700">

        <h2>Drift Summary</h2>

        {{ drift_table }}

    </body>

    </html>
    """

    template = Template(html_template)

    html = template.render(

        total_rules=
            exec_summary["total_rules"],

        failed_rules=
            exec_summary["failed_rules"],

        critical_issues=
            exec_summary["critical_issues"],

        pass_rate=
            exec_summary["pass_rate"],

        rule_table=
            summary_df.to_html(
                index=False,
                escape=False
            ),

        drift_table=
            drift_df.to_html(
                index=False
            )

    )

    with open(
        "reports/dq_report.html",
        "w"
    ) as f:

        f.write(html)

    log("HTML report generated")


# -----------------------------------
# Full Report Pipeline
# -----------------------------------

def build_full_report(
    rule_results,
    drift_df
):

    summary_df = rules_summary(
        rule_results
    )

    exec_summary = executive_summary(
        summary_df
    )

    plot_failures(summary_df)

    generate_html_report(
        summary_df,
        exec_summary,
        drift_df
    )

    log("Full reporting pipeline completed")
