# MPC Research Domain Configuration

## User Information
- Working Directory: /home/yutong_wu/tianyuan_nie
- Research Domain: Multi-Party Computation (MPC), Secure Model Training/Inference
- Conda Environment: arxiv-mpc (dedicated environment, not shaft2)

## Search Keywords

### Full Query (for v4 API)
```python
query = "(ti:\"multi-party computation\" OR abs:\"multi-party computation\" OR "
query += "ti:\"MPC\" OR abs:\"MPC\" OR "
query += "ti:\"secure training\" OR abs:\"secure training\" OR "
query += "ti:\"secure inference\" OR abs:\"secure inference\" OR "
query += "ti:\"privacy-preserving\" OR abs:\"privacy-preserving\" OR "
query += "ti:\"homomorphic encryption\" OR abs:\"homomorphic encryption\" OR "
query += "ti:\"zero-knowledge\" OR abs:\"zero-knowledge\" OR "
query += "ti:\"secret sharing\" OR abs:\"secret sharing\" OR "
query += "ti:\"secure model\" OR abs:\"secure model\" OR "
query += "ti:\"encrypted inference\" OR abs:\"encrypted inference\" OR "
query += "ti:\"encrypted training\" OR abs:\"encrypted training\")"
```

### Simplified Query (to avoid 429)
```python
query = "cat:cs.CR OR cat:cs.LG"
```

## Scheduled Task Setup
- Schedule Time: Every Saturday at 9:00 AM
- Cron Expression: 0 9 * * 6
- Recommended: Use cronjob tool (not manual crontab)
- Task Name: arxiv-mpc-weekly
- Delivery Target: origin (current session)

## Directory Structure
```
/home/yutong_wu/tianyuan_nie/
├── arxiv_mpc_search.py       # Main script (no PDF download)
├── arxiv_mpc_weekly.sh       # Wrapper script
└── paper/
    ├── .last_run            # Last run time
    ├── .delivery_target     # Feishu delivery target
    ├── arxiv_search.log     # Log
    ├── 20260519_163855/    # Run results directory
    │   ├── summary.md
    │   └── (no PDFs)
    └── ...
```

## Script Features
- Uses dedicated conda environment: /home/yutong_wu/miniconda3/envs/arxiv-mpc
- No PDF downloads, only abstract analysis
- Extracts core contributions, methods, etc.
- Supports incremental search (via .last_run)
- Generates Markdown summary document

## arXiv Python Library v4.x Key Points
- Must create `arxiv.Client()` instance
- Use `client.results(search)` to get results
- Use `client.download_pdf(paper, filename=...)` to download PDFs (not used in this project)
- Add try/except for HTTP 429 handling

## Cronjob Command Examples
```bash
# Create task
cronjob action=create name=arxiv-mpc-weekly schedule="0 9 * * 6" prompt="In /home/yutong_wu/tianyuan_nie directory, use /home/yutong_wu/miniconda3/envs/arxiv-mpc/bin/python to run arxiv_mpc_search.py. After completion, find the latest summary.md file (in the timestamped folder under paper/), read its content and send it to the current session." deliver="origin"

# List tasks
cronjob action=list

# Run once
cronjob action=run job_id=<job_id>

# Pause/resume
cronjob action=pause job_id=<job_id>
cronjob action=resume job_id=<job_id>
```