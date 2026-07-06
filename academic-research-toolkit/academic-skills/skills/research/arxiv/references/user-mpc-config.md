# User MPC Paper Search Configuration & Preferences

## User Environment Information
- **Working Directory**: `/home/yutong_wu/tianyuan_nie`
- **Dedicated Conda Environment**: `arxiv-mpc`
  - Python 3.10
  - Installed Dependencies: `arxiv`, `requests`, `beautifulsoup4`
- **Existing Project Directories**:
  - `/home/yutong_wu/tianyuan_nie/MPCLoRA_latest/`
  - `/home/yutong_wu/tianyuan_nie/paper/`

## User Search Keywords
```python
query = "(
ti:\"multi-party computation\" OR abs:\"multi-party computation\" OR
ti:\"MPC\" OR abs:\"MPC\" OR
ti:\"secure training\" OR abs:\"secure training\" OR
ti:\"secure inference\" OR abs:\"secure inference\" OR
ti:\"privacy-preserving\" OR abs:\"privacy-preserving\" OR
ti:\"homomorphic encryption\" OR abs:\"homomorphic encryption\" OR
ti:\"zero-knowledge\" OR abs:\"zero-knowledge\" OR
ti:\"secret sharing\" OR abs:\"secret sharing\"
)"
```

## User Preferences
- ❌ **PDF Download Disabled**: Only extract article abstract and main contributions
- ✅ **Incremental Search**: Use `.last_run` file to track last run time
- ✅ **Include arXiv Links in Summary**: Each paper title links to arXiv
- ✅ **Extract Core Contributions**: Extract key points from abstract
- ✅ **Scheduled Task**: Run every Saturday at 9:00 AM
- ✅ **Feishu Delivery**: Send results to current session

## Created Scripts
- `/home/yutong_wu/tianyuan_nie/arxiv_mpc_search.py` - Main search script
- `/home/yutong_wu/tianyuan_nie/arxiv_mpc_weekly.sh` - Shell wrapper script

## Notes
- Ensure running in correct working directory
- Use dedicated Conda environment
- arXiv API v4.x requires `arxiv.Client()` pattern
- API may return 429 (too many requests), need exception handling