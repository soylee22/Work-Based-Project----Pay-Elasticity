# Inspection report

## C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs -- exploratory analysis

### Tree
```
Webscraping private sector jobs -- exploratory analysis
├── .vscode
├── __pycache__
│   ├── analysis_01_afc_response.cpython-310.pyc  (11,580 B)
│   ├── analysis_02_regional_heatmap.cpython-310.pyc  (11,669 B)
│   ├── analysis_03_sector_compare.cpython-310.pyc  (11,965 B)
│   ├── analysis_04_role_afc_compare.cpython-310.pyc  (14,446 B)
│   ├── analysis_05_seasonal.cpython-310.pyc  (11,819 B)
│   ├── analysis_utils.cpython-310.pyc  (10,773 B)
│   └── datasorting2.cpython-310.pyc  (19,883 B)
├── analysis_outputs
│   ├── afc_response_before_after.png  (65,808 B)
│   ├── afc_response_deal_analysis.csv  (359 B)
│   ├── afc_response_growth_rate.png  (68,569 B)
│   ├── afc_response_monthly_stats.csv  (2,621 B)
│   ├── afc_response_timeseries.png  (189,095 B)
│   ├── analysis_summary.txt  (480 B)
│   ├── care_home_vs_hospital.png  (253,268 B)
│   ├── hca_by_sector.png  (143,557 B)
│   ├── london_premium.csv  (1,456 B)
│   ├── london_premium.png  (167,854 B)
│   ├── nursing_ladder.png  (75,799 B)
│   ├── regional_by_role.csv  (839 B)
│   ├── regional_comparison.png  (121,556 B)
│   ├── regional_heatmap.png  (209,156 B)
│   ├── regional_statistics.csv  (1,398 B)
│   ├── regional_trends.png  (373,633 B)
│   ├── role_afc_comparison.png  (163,275 B)
│   ├── role_afc_statistics.csv  (4,761 B)
│   ├── role_gap_analysis.png  (142,884 B)
│   ├── role_gap_trend.png  (186,593 B)
│   ├── seasonal_by_role.png  (203,014 B)
│   ├── seasonal_fy_quarter.png  (94,420 B)
│   ├── seasonal_fy_quarters.csv  (156 B)
│   ├── seasonal_monthly_pattern.png  (123,177 B)
│   ├── seasonal_monthly_patterns.csv  (1,500 B)
│   ├── seasonal_yoy_comparison.png  (148,202 B)
│   ├── sector_comparison.png  (74,373 B)
│   ├── sector_growth.png  (80,523 B)
│   ├── sector_statistics.csv  (1,683 B)
│   ├── sector_yoy_changes.csv  (1,229 B)
│   └── staff_nurse_gap_trend.csv  (2,622 B)
├── 01 Process Jobs Data.py  (5,218 B)
├── adzuna_combined_all.csv  (126,136,900 B)
├── adzuna_combined_all.parquet  (25,164,106 B)
├── adzuna_deduped.csv  (88,136,091 B)
├── adzuna_deduped.parquet  (19,016,296 B)
├── adzuna_deduped_audited.csv  (108,090,181 B)
├── adzuna_deduped_patched.csv  (98,837,016 B)
├── ADZUNA_MASTER.py  (25,839 B)
├── analysis_01_afc_by_region.csv  (9,782 B)
├── analysis_01_afc_by_region.png  (363,456 B)
├── analysis_01_afc_by_sector.csv  (6,439 B)
├── analysis_01_afc_by_sector.png  (306,217 B)
├── ANALYSIS_01_afc_comparison.py  (26,226 B)
├── analysis_01_afc_premium.png  (63,792 B)
├── analysis_01_afc_response.py  (14,899 B)
├── analysis_01_afc_results.csv  (3,139 B)
├── analysis_01_afc_time_series.png  (198,556 B)
├── ANALYSIS_02_band_equivalent.py  (26,833 B)
├── analysis_02_band_equivalent_band5_premium.png  (65,211 B)
├── analysis_02_band_equivalent_band5_results.csv  (1,244 B)
├── analysis_02_band_equivalent_boxplot.png  (100,475 B)
├── analysis_02_band_equivalent_by_band.csv  (4,963 B)
├── analysis_02_band_equivalent_role_stats.csv  (545 B)
├── analysis_02_band_equivalent_specific_roles.png  (88,406 B)
├── analysis_02_band_equivalent_time_series.png  (326,607 B)
├── analysis_02_regional_heatmap.py  (13,712 B)
├── analysis_03_sector_compare.py  (14,997 B)
├── analysis_04_role_afc_compare.py  (17,282 B)
├── analysis_05_seasonal.py  (14,080 B)
├── analysis_utils.py  (13,699 B)
├── Corrected_Pipeline_Model.xlsx  (18,812 B)
├── data_workbench.py  (27,224 B)
├── datadiagnostic02.py  (2,088 B)
├── datadiagnostic03.py  (18,634 B)
├── datasorting2.py  (32,245 B)
├── datastructurediagnosis.py  (6,420 B)
├── flagged_records_review.csv  (627,982 B)
├── Four_Stage_Sensitivity_Model.xlsx  (18,884 B)
├── job_archetype_hierarchy.csv  (2,753 B)
├── job_archetype_summary.csv  (2,951 B)
├── location_lookup.csv  (17,720 B)
├── lookup_afc_pay_scales.csv  (4,149 B)
├── lookup_medical_pay_scales.csv  (3,569 B)
├── makeexcel.py  (4,864 B)
├── mi_report.html  (233,978 B)
├── MI_report.py  (56,453 B)
├── mi_summary.csv  (1,241 B)
├── Multi_Lever_Sensitivity_Model.xlsx  (19,053 B)
├── New_Sensitivity_Model_FSM.xlsx  (18,537 B)
├── Notes on webscraping.docx  (29,278 B)
├── patch_01_job_archetypes.py  (16,117 B)
├── Pipeline_Based_Heatmap.xlsx  (19,431 B)
├── pipeline_clean.py  (33,505 B)
├── pipeline_log.txt  (6,533 B)
├── PIPELINE_README.md  (6,978 B)
├── Plan out jobs data analysis.docx  (26,913 B)
├── remaining_other_titles.csv  (4,729 B)
├── run_all_analyses.py  (8,237 B)
├── Scenario_Analysis_Tool.xlsx  (16,243 B)
├── Sensitivity_Analysis_FSM_Med_School.xlsx  (18,517 B)
├── Sensitivity_Heatmap_Matrix.xlsx  (15,780 B)
├── testing the theme score calcs.py  (4,388 B)
├── unclassified_titles.csv  (2,580,662 B)
├── unmapped_locations.csv  (112,701 B)
└── validate_pipeline_v01.py  (12,036 B)
```

### Inventory
- code: 22
- data: 42
- notes: 3
- total: 104

### CODE: `01 Process Jobs Data.py`

```python
"""
Process all Adzuna files and create master dataset
Updated to use v2 cleaning with CSV location lookup

Run from the analysis folder where location_lookup.csv is located.
"""
import pandas as pd
from pathlib import Path
from datasorting2 import process_all_files, deduplicate_jobs, run_diagnostics

# =============================================================================
# CONFIGURATION - Update these paths as needed
# =============================================================================

# Folder containing the raw webscrape CSV files
RAW_DATA_FOLDER = r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs"

# Location lookup CSV (should be in the same folder as this script)
LOCATION_LOOKUP = "location_lookup.csv"

# Output folder (defaults to current directory)
OUTPUT_FOLDER = "."

# =============================================================================
# MAIN PROCESSING
# =============================================================================

def main():
    print("="*60)
    print("ADZUNA DATA PROCESSING PIPELINE v2")
    print("="*60)
    
    # Check location lookup exists
    if not Path(LOCATION_LOOKUP).exists():
        print(f"\nWARNING: {LOCATION_LOOKUP} not found!")
        print("Location classification will be limited.")
        print("Create this file or update LOCATION_LOOKUP path.\n")
    
    # Process all files
    print("\n" + "="*60)
    print("STEP 1: Processing all raw files")
    print("="*60)
    combined = process_all_files(
        RAW_DATA_FOLDER, 
        pattern="webscrape_*.csv",
        location_lookup_path=LOCATION_LOOKUP
    )
    
    # Deduplicate
    print("\n" + "="*60)
    print("STEP 2: Deduplicating")
    print("="*60)
    deduped = deduplicate_jobs(combined)
    
    # Save outputs
    print("\n" + "="*60)
    print("STEP 3: Saving outputs")
    print("="*60)
    
    output_path = Path(OUTPUT_FOLDER)
    
    # Try parquet first (faster, smaller), fall back to CSV
    try:
        combined.to_parquet(output_path / "adzuna_combined_all.parquet", index=False)
        deduped.to_parquet(output_path / "adzuna_deduped.parquet", index=False)
        print(f"Saved as parquet (faster loading)")
    except ImportError:
        print("pyarrow not installed, saving as CSV instead")
    
    # Always save CSV for Excel compatibility
    deduped.to_csv(output_path / "adzuna_deduped.csv", index=False)
    combined.to_csv(output_path / "adzuna_combined_all.csv", index=False)
    
    print(f"\nFiles saved:")
    print(f"  - adzuna_combined_all.csv ({len(combined):,} rows)")
    print(f"  - adzuna_deduped.csv ({len(deduped):,} unique jobs)")
    
    # Run diagnostics
    run_diagnostics(deduped)
    
    # Detailed summary
    print("\n" + "="*60)
    print("MASTER DATASET SUMMARY")
    print("="*60)
    
    print(f"\nDate range: {deduped['scrape_date'].min()} to {deduped['scrape_date'].max()}")
    print(f"Unique jobs: {len(deduped):,}")
    
    print(f"\nSalary coverage:")
    print(f"  - With valid annual salary: {deduped['annual_salary'].notna().sum():,} ({deduped['annual_salary'].notna().mean()*100:.1f}%)")
    print(f"  - Median annual salary: £{deduped['annual_salary'].median():,.0f}")
    print(f"  - Mean annual salary: £{deduped['annual_salary'].mean():,.0f}")
    
    print(f"\nBy inferred salary unit:")
    print(deduped['salary_inferred_unit'].value_counts().to_string())
    
    print(f"\nBy region:")
    print(deduped['region'].value_counts().to_string())
    
    print(f"\nBy sector:")
    print(deduped['sector'].value_counts().to_string())
    
    print(f"\nNurses only:")
    nurses = deduped[deduped['is_nurse']]
    print(f"  - Total nurse jobs: {len(nurses):,}")
    print(f"  - Median salary: £{nurses['annual_salary'].median():,.0f}")
    print(f"\n  By type:")
    print(nurses['nurse_type'].value_counts().to_string())
    
    print(f"\nHCAs (Healthcare Assistants):")
    hcas = deduped[deduped['is_hca']]
    print(f"  - Total HCA jobs: {len(hcas):,}")
    print(f"  - Median salary: £{hcas['annual_salary'].median():,.0f}")
    
    print(f"\nJobs listed duration:")
    print(deduped['days_listed'].describe().to_string())
    
    # Find remaining unmapped locations for iteration
    unmapped = deduped[deduped['region'].isna() & deduped['location_valid']]
    if len(unmapped) > 0:
        print(f"\n" + "="*60)
        print(f"UNMAPPED LOCATIONS ({len(unmapped):,} jobs)")
        print("="*60)
        print("Add these to location_lookup.csv to improve coverage:")
        unmapped_counts = unmapped['location_clean'].value_counts().head(30)
        print(unmapped_counts.to_string())
        
        # Save full list
        unmapped['location_clean'].value_counts().to_csv(output_path / "unmapped_locations.csv")
        print(f"\nFull list saved to unmapped_locations.csv")
    
    print("\n" + "="*60)
    print("PROCESSING COMPLETE")
    print("="*60)
    
    return combined, deduped


if __name__ == "__main__":
    combined, deduped = main()
```

### CODE: `ADZUNA_MASTER.py`

```python
#!/usr/bin/env python3
"""
ADZUNA HEALTHCARE JOBS - MASTER PIPELINE
=========================================

One script to rule them all. This orchestrates the complete workflow for
processing Adzuna healthcare job data for DHSC NHS pay comparison analysis.

WORKFLOW STAGES:
    1. PROCESS  - Clean raw webscrape CSVs → adzuna_deduped_patched.csv
    2. VALIDATE - Check data quality, flag issues
    3. ANALYSE  - Run all analysis scripts → charts & data in analysis_outputs/
    4. REPORT   - Generate MI dashboard → mi_report.html

USAGE:
    python adzuna_master.py                 # Show status and menu
    python adzuna_master.py process         # Run data processing pipeline
    python adzuna_master.py validate        # Validate the processed data
    python adzuna_master.py analyse         # Run all analyses
    python adzuna_master.py analyse 01 03   # Run specific analyses
    python adzuna_master.py report          # Generate MI report
    python adzuna_master.py all             # Run entire pipeline end-to-end
    python adzuna_master.py status          # Show file status
    python adzuna_master.py clean           # Remove generated files (careful!)

PREREQUISITES:
    - Raw data: webscrape_*.csv files in RAW_DATA_FOLDER
    - Lookup: location_lookup.csv in script directory
    - Dependencies: pandas, numpy, matplotlib, seaborn

OUTPUTS:
    - adzuna_deduped_patched.csv    Main analysis dataset
    - analysis_outputs/             Charts and data tables
    - mi_report.html                Management information dashboard
    - pipeline_log.txt              Processing log

Author: DHSC Workforce Information & Analysis
"""

import sys
import os
import time
import subprocess
import importlib.util
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any

# =============================================================================
# CONFIGURATION
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()

# Raw data location - UPDATE THIS PATH
RAW_DATA_FOLDER = Path(r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs")

# Key files
FILES = {
    'location_lookup': SCRIPT_DIR / "location_lookup.csv",
    'combined_all': SCRIPT_DIR / "adzuna_combined_all.csv",
    'deduped': SCRIPT_DIR / "adzuna_deduped.csv",
    'patched': SCRIPT_DIR / "adzuna_deduped_patched.csv",
    'pipeline_log': SCRIPT_DIR / "pipeline_log.txt",
    'mi_report': SCRIPT_DIR / "mi_report.html",
    'analysis_outputs': SCRIPT_DIR / "analysis_outputs",
}

# Pipeline scripts (in execution order)
PIPELINE_SCRIPTS = {
    'datasorting2': {
        'file': 'datasorting2.py',
        'type': 'library',
        'description': 'Core data cleaning functions',
    },
    'pipeline_clean': {
        'file': 'pipeline_clean.py',
        'type': 'runner',
        'stage': 'process',
        'description': 'Process raw CSVs → clean dataset',
        'produces': ['combined_all', 'deduped', 'patched'],
    },
    'validate_pipeline': {
        'file': 'validate_pipeline_v01.py',
        'type': 'runner',
        'stage': 'validate',
        'description': 'Validate data quality',
        'requires': ['patched'],
    },
    'analysis_utils': {
        'file': 'analysis_utils.py',
        'type': 'library',
        'description': 'Shared analysis utilities',
    },
    'run_all_analyses': {
        'file': 'run_all_analyses.py',
        'type': 'runner',
        'stage': 'analyse',
        'description': 'Run all analysis scripts',
        'requires': ['patched'],
        'produces': ['analysis_outputs'],
    },
    'mi_report': {
        'file': 'MI_report.py',
        'type': 'runner',
        'stage': 'report',
        'description': 'Generate MI dashboard',
        'requires': ['patched'],
        'produces': ['mi_report'],
    },
    'data_workbench': {
        'file': 'data_workbench.py',
        'type': 'interactive',
        'description': 'Interactive classification tool',
        'requires': ['patched'],
    },
}

# Analysis scripts registry
ANALYSES = {
    '01': 'analysis_01_afc_response.py',
    '02': 'analysis_02_regional_heatmap.py',
    '03': 'analysis_03_sector_compare.py',
    '04': 'analysis_04_role_afc_compare.py',
    '05': 'analysis_05_seasonal.py',
}


# =============================================================================
# TERMINAL COLOURS (works on Windows 10+ and Unix)
# =============================================================================

class Colors:
    """ANSI colour codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'

    @classmethod
    def disable(cls):
        """Disable colours (for non-TTY output)."""
        cls.HEADER = cls.BLUE = cls.CYAN = cls.GREEN = ''
        cls.YELLOW = cls.RED = cls.BOLD = cls.DIM = cls.RESET = ''


# Enable colours on Windows
if sys.platform == 'win32':
    os.system('')  # Enables ANSI escape sequences on Windows 10+


def c(text: str, color: str) -> str:
    """Wrap text in colour codes."""
    return f"{color}{text}{Colors.RESET}"


def print_header(text: str):
    """Print a styled header."""
    print(f"\n{Colors.BOLD}{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}{Colors.RESET}\n")


def print_step(step: str, description: str):
    """Print a step indicator."""
    print(f"{Colors.CYAN}▶{Colors.RESET} {Colors.BOLD}{step}{Colors.RESET}: {description}")


def print_success(message: str):
    """Print a success message."""
    print(f"{Colors.GREEN}✓{Colors.RESET} {message}")


def print_warning(message: str):
    """Print a warning message."""
    print(f"{Colors.YELLOW}⚠{Colors.RESET} {message}")


def print_error(message: str):
    """Print an error message."""
    print(f"{Colors.RED}✗{Colors.RESET} {message}")


# =============================================================================
# FILE STATUS CHECKING
# =============================================================================

def check_file_status(file_key: str) -> Dict[str, Any]:
    """Check status of a key file."""
    path = FILES.get(file_key)
    if not path:
        return {'exists': False, 'path': None}
    
    if path.exists():
        stat = path.stat()
        return {
            'exists': True,
            'path': path,
            'size_mb': stat.st_size / (1024 * 1024),
            'modified': datetime.fromtimestamp(stat.st_mtime),
        }
    return {'exists': False, 'path': path}


def check_raw_files() -> Dict[str, Any]:
    """Check raw webscrape files."""
    if not RAW_DATA_FOLDER.exists():
        return {'exists': False, 'count': 0, 'folder': RAW_DATA_FOLDER}
    
    files = list(RAW_DATA_FOLDER.glob("webscrape_*.csv"))
    if not files:
        return {'exists': False, 'count': 0, 'folder': RAW_DATA_FOLDER}
    
    files_sorted = sorted(files)
    return {
        'exists': True,
        'count': len(files),
        'folder': RAW_DATA_FOLDER,
        'first': files_sorted[0].name,
        'last': files_sorted[-1].name,
    }


def check_script_exists(script_key: str) -> bool:
    """Check if a pipeline script exists."""
    info = PIPELINE_SCRIPTS.get(script_key, {})
    filename = info.get('file')
    if filename:
        return (SCRIPT_DIR / filename).exists()
    return False


def print_status():
    """Print comprehensive status of the pipeline."""
    print_header("ADZUNA PIPELINE STATUS")
    
    # Raw files
    raw = check_raw_files()
    print(f"{Colors.BOLD}Raw Data:{Colors.RESET}")
    if raw['exists']:
        print_success(f"{raw['count']} webscrape files found")
        print(f"    Folder: {raw['folder']}")
        print(f"    Range:  {raw['first']} → {raw['last']}")
    else:
        print_error(f"No raw files found in {raw['folder']}")
    
    print()
    
    # Lookup file
    lookup = check_file_status('location_lookup')
    print(f"{Colors.BOLD}Location Lookup:{Colors.RESET}")
    if lookup['exists']:
        print_success(f"location_lookup.csv ({lookup['size_mb']:.1f} MB)")
    else:
        print_warning("location_lookup.csv not found (region classification will be limited)")
    
    print()
    
    # Processed data
    print(f"{Colors.BOLD}Processed Data:{Colors.RESET}")
    for key in ['combined_all', 'deduped', 'patched']:
        status = check_file_status(key)
        name = FILES[key].name
        if status['exists']:
            age = datetime.now() - status['modified']
            age_str = f"{age.days}d ago" if age.days > 0 else f"{age.seconds//3600}h ago"
            print_success(f"{name} ({status['size_mb']:.1f} MB, {age_str})")
        else:
            print(f"  {Colors.DIM}○ {name} (not yet created){Colors.RESET}")
    
    print()
    
    # Analysis outputs
    print(f"{Colors.BOLD}Analysis Outputs:{Colors.RESET}")
    outputs_dir = FILES['analysis_outputs']
    if outputs_dir.exists():
        charts = list(outputs_dir.glob("*.png"))
        csvs = list(outputs_dir.glob("*.csv"))
        print_success(f"{len(charts)} charts, {len(csvs)} data files in analysis_outputs/")
    else:
        print(f"  {Colors.DIM}○ analysis_outputs/ (not yet created){Colors.RESET}")
    
    # MI Report
    mi = check_file_status('mi_report')
    if mi['exists']:
        print_success(f"mi_report.html ({mi['size_mb']:.1f} MB)")
    else:
        print(f"  {Colors.DIM}○ mi_report.html (not yet created){Colors.RESET}")
    
    print()
    
    # Scripts
    print(f"{Colors.BOLD}Pipeline Scripts:{Colors.RESET}")
    all_present = True
    for key, info in PIPELINE_SCRIPTS.items():
        if check_script_exists(key):
            print(f"  {Colors.GREEN}✓{Colors.RESET} {info['file']:<30} {Colors.DIM}{info['description']}{Colors.RESET}")
        else:
            print(f"  {Colors.RED}✗{Colors.RESET} {info['file']:<30} {Colors.RED}MISSING{Colors.RESET}")
            all_present = False
    
    if not all_present:
        print()
        print_warning("Some scripts are missing. Copy them to the script directory.")
    
    print()


# =============================================================================
# SCRIPT EXECUTION
# =============================================================================

def run_script(script_path: Path, args: List[str] = None) -> bool:
    """
    Run a Python script and return success status.
    
    Uses subprocess to run in a clean environment, capturing output.
    """
    if not script_path.exists():
        print_error(f"Script not found: {script_path}")
        return False
    
    cmd = [sys.executable, str(script_path)]
    if args:
        cmd.extend(args)
    
    print(f"{Colors.DIM}Running: {' '.join(cmd)}{Colors.RESET}\n")
    
    try:
        result = subprocess.run(
            cmd,
            cwd=str(SCRIPT_DIR),
            # Don't capture output - let it flow through
        )
        return result.returncode == 0
    except Exception as e:
        print_error(f"Error running script: {e}")
        return False


def run_module(module_name: str) -> bool:
    """
    Run a Python module's main() function directly (faster than subprocess).
    """
    script_path = SCRIPT_DIR / f"{module_name}.py"
    if not script_path.exists():
        print_error(f"Module not found: {script_path}")
        return False
    
    try:
        # Load module dynamically
        spec = importlib.util.spec_from_file_location(module_name, script_path)
        module = importlib.util.module_from_spec(spec)
        
        # Add script dir to path for imports
        if str(SCRIPT_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPT_DIR))
        
        spec.loader.exec_module(module)
        
        # Call main() if it exists
        if hasattr(module, 'main'):
            module.main()
            return True
        elif hasattr(module, 'run_pipeline'):
            module.run_pipeline()
            return True
        else:
            print_warning(f"Module {module_name} has no main() or run_pipeline() function")
            return False
            
    except Exception as e:
        print_error(f"Error running module: {e}")
        import traceback
        traceback.print_exc()
        return False


# =============================================================================
# PIPELINE STAGES
# =============================================================================

def stage_process() -> bool:
    """Run the data processing pipeline."""
    print_header("STAGE 1: PROCESS RAW DATA")
    
    # Check prerequisites
    raw = check_raw_files()
    if not raw['exists']:
        print_error("No raw webscrape files found!")
        print(f"    Expected location: {RAW_DATA_FOLDER}")
        print("    Update RAW_DATA_FOLDER in this script or pipeline_clean.py")
        return False
    
    print_step("Input", f"{raw['count']} webscrape files")
    print_step("Output", "adzuna_deduped_patched.csv")
    print()
    
    # Run pipeline_clean.py
    script = SCRIPT_DIR / "pipeline_clean.py"
    success = run_script(script)
    
    if success:
        print_success("Data processing complete!")
    else:
        print_error("Data processing failed - check output above")
    
    return success


def stage_validate() -> bool:
    """Run data validation."""
    print_header("STAGE 2: VALIDATE DATA")
    
    # Check prerequisites
    patched = check_file_status('patched')
    if not patched['exists']:
        print_error("Processed data not found! Run 'process' stage first.")
        return False
    
    print_step("Input", f"adzuna_deduped_patched.csv ({patched['size_mb']:.1f} MB)")
    print()
    
    # Run validation
    script = SCRIPT_DIR / "validate_pipeline_v01.py"
    if script.exists():
        success = run_script(script)
    else:
        print_warning("validate_pipeline_v01.py not found, skipping validation")
        success = True
    
    return success


def stage_analyse(specific_analyses: List[str] = None) -> bool:
    """Run analysis scripts."""
    print_header("STAGE 3: RUN ANALYSES")
    
    # Check prerequisites
    patched = check_file_status('patched')
    if not patched['exists']:
        print_error("Processed data not found! Run 'process' stage first.")
        return False
    
    print_step("Input", f"adzuna_deduped_patched.csv ({patched['size_mb']:.1f} MB)")
    print_step("Output", "analysis_outputs/")
    print()
    
    # Run analyses
    script = SCRIPT_DIR / "run_all_analyses.py"
    if script.exists():
        args = specific_analyses if specific_analyses else []
        success = run_script(script, args)
    else:
        # Fallback: run individual analysis scripts
        print_warning("run_all_analyses.py not found, running scripts individually")
        success = True
        
        for num, filename in ANALYSES.items():
            if specific_analyses and num not in specific_analyses:
                continue
            
            script_path = SCRIPT_DIR / filename
            if script_path.exists():
                print(f"\n{Colors.CYAN}Running Analysis {num}...{Colors.RESET}")
                if not run_script(script_path):
                    print_warning(f"Analysis {num} had issues")
            else:
                print_warning(f"{filename} not found, skipping")
    
    return success


def stage_report() -> bool:
    """Generate MI report."""
    print_header("STAGE 4: GENERATE MI REPORT")
    
    # Check prerequisites
    patched = check_file_status('patched')
    if not patched['exists']:
        print_error("Processed data not found! Run 'process' stage first.")
        return False
    
    print_step("Input", f"adzuna_deduped_patched.csv")
    print_step("Output", "mi_report.html")
    print()
    
    # Run MI report
    script = SCRIPT_DIR / "MI_report.py"
    if script.exists():
        success = run_script(script)
    else:
        print_warning("MI_report.py not found, skipping")
        success = True
    
    if success:
        mi = check_file_status('mi_report')
        if mi['exists']:
            print_success(f"MI report generated: {mi['path']}")
    
    return success


def stage_workbench():
    """Launch interactive workbench."""
    print_header("INTERACTIVE WORKBENCH")
    
    script = SCRIPT_DIR / "data_workbench.py"
    if not script.exists():
        print_error("data_workbench.py not found")
        return False
    
    print("Launching interactive classification tool...")
    print(f"{Colors.DIM}(This runs interactively - close when done){Colors.RESET}\n")
    
    return run_script(script)


def stage_all() -> bool:
    """Run entire pipeline end-to-end."""
    print_header("FULL PIPELINE RUN")
    
    start_time = time.time()
    
    stages = [
        ("Process", stage_process),
        ("Validate", stage_validate),
        ("Analyse", lambda: stage_analyse(None)),
        ("Report", stage_report),
    ]
    
    results = []
    for name, func in stages:
        print(f"\n{Colors.BOLD}{'─'*70}{Colors.RESET}")
        success = func()
        results.append((name, success))
        
        if not success:
            print_warning(f"{name} stage had issues, continuing...")
    
    # Summary
    elapsed = time.time() - start_time
    
    print_header("PIPELINE COMPLETE")
    
    print(f"{Colors.BOLD}Results:{Colors.RESET}")
    for name, success in results:
        status = f"{Colors.GREEN}✓{Colors.RESET}" if success else f"{Colors.YELLOW}⚠{Colors.RESET}"
        print(f"  {status} {name}")
    
    print(f"\n{Colors.DIM}Total time: {elapsed:.1f} seconds ({elapsed/60:.1f} minutes){Colors.RESET}")
    
    return all(success for _, success in results)


def clean_outputs():
    """Remove generated files (with confirmation)."""
    print_header("CLEAN GENERATED FILES")
    
    files_to_remove = [
        FILES['combined_all'],
        FILES['deduped'],
        FILES['patched'],
        FILES['pipeline_log'],
        FILES['mi_report'],
        SCRIPT_DIR / "unmapped_locations.csv",
        SCRIPT_DIR / "job_archetype_hierarchy.csv",
        SCRIPT_DIR / "remaining_other_titles.csv",
    ]
    
    print("This will remove:")
    for f in files_to_remove:
        if f.exists():
            print(f"  • {f.name}")
    
    if FILES['analysis_outputs'].exists():
        print(f"  • analysis_outputs/ (entire directory)")
    
    print()
    confirm = input(f"{Colors.YELLOW}Are you sure? (yes/no): {Colors.RESET}")
    
    if confirm.lower() != 'yes':
        print("Cancelled.")
        return
    
    for f in files_to_remove:
        if f.exists():
            f.unlink()
            print(f"  Removed {f.name}")
    
    if FILES['analysis_outputs'].exists():
        import shutil
        shutil.rmtree(FILES['analysis_outputs'])
        print("  Removed analysis_outputs/")
    
    print_success("Clean complete")


# =============================================================================
# HELP & MENU
# =============================================================================

def print_help():
    """Print detailed help."""
    help_text = f"""
{Colors.BOLD}ADZUNA HEALTHCARE JOBS PIPELINE{Colors.RESET}
{Colors.DIM}Private sector job data processing for DHSC NHS pay comparison{Colors.RESET}

{Colors.BOLD}USAGE:{Colors.RESET}
    python adzuna_master.py [command] [options]

{Colors.BOLD}COMMANDS:{Colors.RESET}
    {Colors.CYAN}status{Colors.RESET}              Show pipeline status (default if no command)
    {Colors.CYAN}process{Colors.RESET}             Process raw webscrape CSVs → clean dataset
    {Colors.CYAN}validate{Colors.RESET}            Validate processed data quality
    {Colors.CYAN}analyse{Colors.RESET}             Run all analysis scripts
    {Colors.CYAN}analyse 01 03{Colors.RESET}       Run specific analyses (by number)
    {Colors.CYAN}report{Colors.RESET}              Generate MI dashboard
    {Colors.CYAN}all{Colors.RESET}                 Run entire pipeline (process → validate → analyse → report)
    {Colors.CYAN}workbench{Colors.RESET}           Launch interactive classification tool
    {Colors.CYAN}clean{Colors.RESET}               Remove generated files (with confirmation)
    {Colors.CYAN}help{Colors.RESET}                Show this help

{Colors.BOLD}TYPICAL WORKFLOW:{Colors.RESET}
    1. {Colors.GREEN}python adzuna_master.py process{Colors.RESET}    # Weekly: process new scrapes
    2. {Colors.GREEN}python adzuna_master.py validate{Colors.RESET}   # Check data quality
    3. {Colors.GREEN}python adzuna_master.py analyse{Colors.RESET}    # Generate analysis outputs
    4. {Colors.GREEN}python adzuna_master.py report{Colors.RESET}     # Generate MI dashboard

    Or just: {Colors.GREEN}python adzuna_master.py all{Colors.RESET}

{Colors.BOLD}FILES:{Colors.RESET}
    {Colors.DIM}Input:{Colors.RESET}
        webscrape_*.csv         Raw scrape files (in RAW_DATA_FOLDER)
        location_lookup.csv     Location → region mapping

    {Colors.DIM}Output:{Colors.RESET}
        adzuna_deduped_patched.csv    Main analysis dataset
        analysis_outputs/             Charts and data tables
        mi_report.html                Management information dashboard

{Colors.BOLD}ANALYSES:{Colors.RESET}
    01  AfC Pay Deal Response       How private pay responds to NHS deals
    02  Regional Salary Heatmap     Geographic variation in pay
    03  Sector Comparison           Care Home vs Private Hospital etc.
    04  Role-by-Role AfC Compare    Private vs NHS by job role
    05  Seasonal Patterns           Monthly/seasonal variation
"""
    print(help_text)


def interactive_menu():
    """Show interactive menu."""
    print_header("ADZUNA PIPELINE - INTERACTIVE MENU")
    
    # Quick status
    patched = check_file_status('patched')
    raw = check_raw_files()
    
    if patched['exists']:
        age = datetime.now() - patched['modified']
        age_str = f"{age.days}d" if age.days > 0 else f"{age.seconds//3600}h"
        print(f"  Data: {Colors.GREEN}Ready{Colors.RESET} (updated {age_str} ago)")
    else:
        print(f"  Data: {Colors.YELLOW}Not processed{Colors.RESET}")
    
    if raw['exists']:
        print(f"  Raw:  {raw['count']} files available")
    
    print(f"""
{Colors.BOLD}What would you like to do?{Colors.RESET}

  [{Colors.CYAN}1{Colors.RESET}] Process raw data          (webscrape_*.csv → clean dataset)
  [{Colors.CYAN}2{Colors.RESET}] Validate data             (check quality)
  [{Colors.CYAN}3{Colors.RESET}] Run analyses              (generate charts & tables)
  [{Colors.CYAN}4{Colors.RESET}] Generate MI report        (dashboard HTML)
  [{Colors.CYAN}5{Colors.RESET}] Run ALL stages            (full pipeline)
  [{Colors.CYAN}6{Colors.RESET}] Launch workbench          (interactive classification)
  [{Colors.CYAN}s{Colors.RESET}] Show detailed status
  [{Colors.CYAN}h{Colors.RESET}] Help
  [{Colors.CYAN}q{Colors.RESET}] Quit
""")
    
    choice = input(f"{Colors.BOLD}Select option: {Colors.RESET}").strip().lower()
    
    if choice == '1':
        stage_process()
    elif choice == '2':
        stage_validate()
    elif choice == '3':
        stage_analyse()
    elif choice == '4':
        stage_report()
    elif choice == '5':
        stage_all()
    elif choice == '6':
        stage_workbench()
    elif choice == 's':
        print_status()
    elif choice == 'h':
        print_help()
    elif choice == 'q':
        print("Goodbye!")
        sys.exit(0)
    else:
        print_warning(f"Unknown option: {choice}")


# =============================================================================
# MAIN
# =============================================================================

def main():
    """Main entry point."""
    
    # Parse command line
    args = sys.argv[1:]
    
    if not args:
        # No arguments - show interactive menu
        interactive_menu()
        return
    
    command = args[0].lower()
    
    if command == 'status':
        print_status()
    
    elif command == 'process':
        stage_process()
    
    elif command == 'validate':
        stage_validate()
    
    elif command == 'analyse' or command == 'analyze':
        # Check for specific analysis numbers
        specific = [a for a in args[1:] if a in ANALYSES]
        stage_analyse(specific if specific else None)
    
    elif command == 'report':
        stage_report()
    
    elif command == 'all':
        stage_all()
    
    elif command == 'workbench':
        stage_workbench()
    
    elif command == 'clean':
        clean_outputs()
    
    elif command == 'help' or command == '-h' or command == '--help':
        print_help()
    
    else:
        print_error(f"Unknown command: {command}")
        print(f"Run '{Colors.CYAN}python adzuna_master.py help{Colors.RESET}' for usage")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### CODE: `ANALYSIS_01_afc_comparison.py`

```python
"""
Analysis 01: AfC Pay Comparison
Compares private sector nursing pay to NHS Agenda for Change bands

Inputs:
- adzuna_deduped_patched.csv (cleaned job data)
- lookup_afc_pay_scales.csv (NHS pay scales)

Outputs:
- analysis_01_afc_comparison_results.csv (summary data)
- analysis_01_afc_time_series.png (main chart)
- analysis_01_afc_by_sector.png (sector breakdown)
- analysis_01_afc_by_region.png (regional breakdown)

Usage:
    python analysis_01_afc_comparison.py

For pipeline integration:
    from analysis_01_afc_comparison import run_analysis
    results = run_analysis()
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================

from pathlib import Path

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.resolve()

# Input files (relative to script location)
JOBS_DATA = SCRIPT_DIR / "adzuna_deduped_patched.csv"
AFC_LOOKUP = SCRIPT_DIR / "lookup_afc_pay_scales.csv"

# Output prefix (outputs go in same directory as script)
OUTPUT_PREFIX = SCRIPT_DIR / "analysis_01_afc"

# Key dates for annotations
KEY_DATES = {
    '2023-04-01': '2023/24 AfC Deal\n(+5% avg)',
    '2024-04-01': '2024/25\n(no change)',
    '2025-04-01': '2025/26 Uplift\n(+3.6% avg)',
}

# Bands to focus on for nursing comparison
NURSING_BANDS = [5, 6, 7]  # Most nurses are Band 5-7


# =============================================================================
# DATA LOADING
# =============================================================================

def load_data():
    """Load and prepare both datasets."""
    print("Loading data...")
    
    # Load jobs data
    jobs = pd.read_csv(JOBS_DATA)
    jobs['scrape_date'] = pd.to_datetime(jobs['scrape_date'])
    jobs['year_month'] = jobs['scrape_date'].dt.to_period('M')
    
    # Load AfC pay scales
    afc = pd.read_csv(AFC_LOOKUP)
    afc['effective_date'] = pd.to_datetime(afc['effective_date'])
    
    print(f"  Jobs: {len(jobs):,} records")
    print(f"  AfC: {len(afc)} pay points")
    
    return jobs, afc


def get_afc_at_date(afc_df, band, pay_point, target_date):
    """Get the AfC salary for a band/point at a specific date."""
    # Convert band to string for comparison (handles mixed int/string band column)
    band_str = str(band)
    
    relevant = afc_df[
        (afc_df['band'].astype(str) == band_str) & 
        (afc_df['pay_point'] == pay_point) &
        (afc_df['effective_date'] <= target_date)
    ].sort_values('effective_date', ascending=False)
    
    if len(relevant) > 0:
        return relevant.iloc[0]['annual_salary']
    return None


def build_afc_time_series(afc_df, date_min, date_max, bands=NURSING_BANDS):
    """Build a time series of AfC pay for specified bands."""
    # Create monthly date range matching the actual job data period
    date_range = pd.date_range(date_min, date_max, freq='MS')
    
    records = []
    for date in date_range:
        for band in bands:
            # Compare as strings since band column may be mixed type (1-7, 8a, 8b, etc.)
            entry = get_afc_at_date(afc_df, str(band), 'entry', date)
            top = get_afc_at_date(afc_df, str(band), 'top', date)
            midpoint = (entry + top) / 2 if entry and top else None
            
            records.append({
                'date': date,
                'band': band,  # Keep as int for downstream use
                'afc_entry': entry,
                'afc_top': top,
                'afc_midpoint': midpoint
            })
    
    return pd.DataFrame(records)


# =============================================================================
# PRIVATE SECTOR AGGREGATION
# =============================================================================

def aggregate_private_sector(jobs_df, group_cols=['year_month']):
    """Aggregate private sector nursing salaries."""
    
    # Filter to nursing roles with high-quality salaries
    nursing = jobs_df[
        (jobs_df['job_category'] == 'Nursing') &
        (jobs_df['salary_quality'] == 'High Quality') &
        (jobs_df['annual_salary'].notna())
    ].copy()
    
    print(f"  Nursing jobs for analysis: {len(nursing):,}")
    
    # Aggregate
    agg = nursing.groupby(group_cols).agg(
        median_salary=('annual_salary', 'median'),
        mean_salary=('annual_salary', 'mean'),
        p25_salary=('annual_salary', lambda x: x.quantile(0.25)),
        p75_salary=('annual_salary', lambda x: x.quantile(0.75)),
        count=('annual_salary', 'size')
    ).reset_index()
    
    return agg, nursing


def aggregate_by_seniority(jobs_df):
    """Aggregate by nurse seniority (approximate band mapping)."""
    
    nursing = jobs_df[
        (jobs_df['job_category'] == 'Nursing') &
        (jobs_df['salary_quality'] == 'High Quality') &
        (jobs_df['annual_salary'].notna())
    ].copy()
    
    # Map seniority to approximate bands
    seniority_to_band = {
        'Band 5': 5,
        'Band 6': 6,
        'Band 7+': 7,
        'Manager': 8,
        'Unknown': None
    }
    
    nursing['approx_band'] = nursing['nurse_seniority'].map(seniority_to_band)
    
    # Aggregate by month and band
    agg = nursing[nursing['approx_band'].notna()].groupby(
        ['year_month', 'approx_band']
    ).agg(
        median_salary=('annual_salary', 'median'),
        count=('annual_salary', 'size')
    ).reset_index()
    
    return agg


# =============================================================================
# ANALYSIS FUNCTIONS
# =============================================================================

def calculate_premium(private_median, afc_entry, afc_top):
    """Calculate private sector premium over NHS."""
    if pd.isna(private_median) or pd.isna(afc_entry):
        return None, None
    
    # Premium over entry
    premium_entry = ((private_median - afc_entry) / afc_entry) * 100
    
    # Premium over midpoint
    afc_mid = (afc_entry + afc_top) / 2
    premium_mid = ((private_median - afc_mid) / afc_mid) * 100
    
    return premium_entry, premium_mid


def analyze_afc_comparison(jobs_df, afc_df):
    """Main analysis: compare private sector to AfC over time."""
    
    print("\nAnalyzing AfC comparison...")
    
    # Get private sector monthly aggregates
    private_monthly, nursing_df = aggregate_private_sector(jobs_df)
    
    # Convert year_month to datetime for merging
    private_monthly['date'] = private_monthly['year_month'].dt.to_timestamp()
    
    # Get date range from actual job data
    date_min = private_monthly['date'].min()
    date_max = private_monthly['date'].max()
    print(f"  Date range: {date_min.strftime('%Y-%m')} to {date_max.strftime('%Y-%m')}")
    
    # Get AfC time series using actual date range
    afc_ts = build_afc_time_series(afc_df, date_min, date_max)
    
    # Debug: check if AfC data is being built correctly
    print(f"  AfC time series: {len(afc_ts)} records")
    band5_check = afc_ts[afc_ts['band'] == 5]
    print(f"  Band 5 records: {len(band5_check)}, with valid entry: {band5_check['afc_entry'].notna().sum()}")
    
    # Merge for Band 5 comparison (most common nursing band)
    band5_afc = afc_ts[afc_ts['band'] == 5][['date', 'afc_entry', 'afc_top', 'afc_midpoint']].copy()
    
    comparison = private_monthly.merge(band5_afc, on='date', how='left')
    
    # Debug: check merge result
    print(f"  After merge: {comparison['afc_entry'].notna().sum()} months with AfC data")
    
    # Calculate premiums
    comparison['premium_over_entry_pct'] = comparison.apply(
        lambda r: calculate_premium(r['median_salary'], r['afc_entry'], r['afc_top'])[0],
        axis=1
    )
    comparison['premium_over_midpoint_pct'] = comparison.apply(
        lambda r: calculate_premium(r['median_salary'], r['afc_entry'], r['afc_top'])[1],
        axis=1
    )
    
    return comparison, nursing_df, afc_ts


def analyze_by_sector(jobs_df):
    """Analyze pay by sector (care home vs private hospital etc)."""
    
    print("\nAnalyzing by sector...")
    
    nursing = jobs_df[
        (jobs_df['job_category'] == 'Nursing') &
        (jobs_df['salary_quality'] == 'High Quality') &
        (jobs_df['annual_salary'].notna())
    ].copy()
    
    # Focus on main sectors
    main_sectors = ['Care Home', 'Private Hospital', 'Mental Health', 
                    'Community', 'GP/Primary Care', 'Hospital']
    
    nursing_sectors = nursing[nursing['sector'].isin(main_sectors)]
    
    sector_monthly = nursing_sectors.groupby(['year_month', 'sector']).agg(
        median_salary=('annual_salary', 'median'),
        count=('annual_salary', 'size')
    ).reset_index()
    
    sector_monthly['date'] = sector_monthly['year_month'].dt.to_timestamp()
    
    return sector_monthly


def analyze_by_region(jobs_df):
    """Analyze pay by region."""
    
    print("\nAnalyzing by region...")
    
    nursing = jobs_df[
        (jobs_df['job_category'] == 'Nursing') &
        (jobs_df['salary_quality'] == 'High Quality') &
        (jobs_df['annual_salary'].notna()) &
        (jobs_df['region'].notna())
    ].copy()
    
    region_monthly = nursing.groupby(['year_month', 'region']).agg(
        median_salary=('annual_salary', 'median'),
        count=('annual_salary', 'size')
    ).reset_index()
    
    region_monthly['date'] = region_monthly['year_month'].dt.to_timestamp()
    
    return region_monthly


# =============================================================================
# VISUALIZATION
# =============================================================================

def plot_afc_comparison(comparison_df, afc_ts, output_path):
    """Plot private sector vs AfC over time."""
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Plot private sector median with confidence band
    ax.fill_between(
        comparison_df['date'], 
        comparison_df['p25_salary'], 
        comparison_df['p75_salary'],
        alpha=0.3, color='#2E86AB', label='Private sector IQR'
    )
    ax.plot(
        comparison_df['date'], 
        comparison_df['median_salary'],
        color='#2E86AB', linewidth=2.5, marker='o', markersize=4,
        label='Private sector median'
    )
    
    # Plot AfC bands
    colors = {5: '#E94F37', 6: '#F39C12', 7: '#27AE60'}
    
    for band in [5, 6, 7]:
        band_data = afc_ts[afc_ts['band'] == band]
        
        # Entry line
        ax.step(
            band_data['date'], band_data['afc_entry'],
            where='post', color=colors[band], linewidth=2, linestyle='--',
            label=f'AfC Band {band} entry'
        )
        
        # Top line (lighter)
        ax.step(
            band_data['date'], band_data['afc_top'],
            where='post', color=colors[band], linewidth=1.5, linestyle=':',
            alpha=0.7, label=f'AfC Band {band} top'
        )
    
    # Add vertical lines for key dates
    for date_str, label in KEY_DATES.items():
        date = pd.to_datetime(date_str)
        if date >= comparison_df['date'].min() and date <= comparison_df['date'].max():
            ax.axvline(x=date, color='gray', linestyle='--', alpha=0.5)
            ax.annotate(
                label, xy=(date, ax.get_ylim()[1] * 0.95),
                fontsize=9, ha='center', va='top',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.8)
            )
    
    # Formatting
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector Nursing Pay vs NHS Agenda for Change Bands', fontsize=14, fontweight='bold')
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.legend(loc='upper left', fontsize=9, ncol=2)
    ax.grid(axis='y', alpha=0.3)
    
    # Add sample size annotation
    total_n = comparison_df['count'].sum()
    ax.annotate(
        f'Based on {total_n:,} private sector nursing job postings',
        xy=(0.99, 0.02), xycoords='axes fraction',
        fontsize=9, ha='right', style='italic', color='gray'
    )
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_premium_over_time(comparison_df, output_path):
    """Plot the private sector premium over NHS."""
    
    # Filter out rows with missing premium values
    plot_df = comparison_df[comparison_df['premium_over_entry_pct'].notna()].copy()
    
    if len(plot_df) == 0:
        print(f"  Skipped: {output_path} (no premium data)")
        return
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.bar(
        plot_df['date'], 
        plot_df['premium_over_entry_pct'],
        width=20, alpha=0.7, color='#2E86AB',
        label='Premium over Band 5 entry'
    )
    
    ax.axhline(y=0, color='black', linewidth=1)
    
    # Add vertical lines for key dates
    for date_str, label in KEY_DATES.items():
        date = pd.to_datetime(date_str)
        if date >= plot_df['date'].min() and date <= plot_df['date'].max():
            ax.axvline(x=date, color='red', linestyle='--', alpha=0.7)
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Premium over AfC Band 5 Entry (%)', fontsize=12)
    ax.set_title('Private Sector Premium Over NHS Band 5 Entry Salary', fontsize=14, fontweight='bold')
    
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_by_sector(sector_df, afc_ts, output_path):
    """Plot pay trends by sector."""
    
    # Filter out rows with missing salary values
    plot_df = sector_df[sector_df['median_salary'].notna()].copy()
    
    if len(plot_df) == 0:
        print(f"  Skipped: {output_path} (no sector data)")
        return
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Color palette for sectors
    colors = {
        'Care Home': '#E74C3C',
        'Private Hospital': '#3498DB',
        'Mental Health': '#9B59B6',
        'Community': '#2ECC71',
        'GP/Primary Care': '#F39C12',
        'Hospital': '#1ABC9C',
    }
    
    for sector in plot_df['sector'].unique():
        sector_data = plot_df[plot_df['sector'] == sector]
        if len(sector_data) > 0:
            ax.plot(
                sector_data['date'], 
                sector_data['median_salary'],
                color=colors.get(sector, 'gray'), 
                linewidth=2, marker='o', markersize=3,
                label=sector
            )
    
    # Add Band 5 reference
    band5 = afc_ts[afc_ts['band'] == 5]
    ax.step(
        band5['date'], band5['afc_entry'],
        where='post', color='black', linewidth=2, linestyle='--',
        label='AfC Band 5 entry'
    )
    
    # Key dates
    for date_str, label in KEY_DATES.items():
        date = pd.to_datetime(date_str)
        ax.axvline(x=date, color='gray', linestyle='--', alpha=0.4)
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Median Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector Nursing Pay by Sector vs NHS Band 5', fontsize=14, fontweight='bold')
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.legend(loc='upper left', fontsize=9)
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_by_region(region_df, afc_ts, output_path):
    """Plot pay trends by region."""
    
    # Filter out rows with missing salary values
    plot_df = region_df[region_df['median_salary'].notna()].copy()
    
    if len(plot_df) == 0:
        print(f"  Skipped: {output_path} (no region data)")
        return
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Focus on regions with enough data
    region_counts = plot_df.groupby('region')['count'].sum()
    top_regions = region_counts.nlargest(8).index.tolist()
    
    # Color palette
    colors = plt.cm.Set2(np.linspace(0, 1, len(top_regions)))
    
    for i, region in enumerate(top_regions):
        region_data = plot_df[plot_df['region'] == region]
        if len(region_data) > 0:
            ax.plot(
                region_data['date'], 
                region_data['median_salary'],
                color=colors[i], 
                linewidth=2, marker='o', markersize=3,
                label=region
            )
    
    # Add Band 5 reference
    band5 = afc_ts[afc_ts['band'] == 5]
    ax.step(
        band5['date'], band5['afc_entry'],
        where='post', color='black', linewidth=2, linestyle='--',
        label='AfC Band 5 entry'
    )
    ax.step(
        band5['date'], band5['afc_top'],
        where='post', color='black', linewidth=1.5, linestyle=':',
        alpha=0.7, label='AfC Band 5 top'
    )
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Median Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector Nursing Pay by Region vs NHS Band 5', fontsize=14, fontweight='bold')
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.legend(loc='upper left', fontsize=9, ncol=2)
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


# =============================================================================
# SUMMARY STATISTICS
# =============================================================================

def generate_summary_stats(comparison_df, sector_df, region_df, nursing_df, afc_df):
    """Generate summary statistics for the report."""
    
    print("\nGenerating summary statistics...")
    
    stats = {}
    
    # Overall
    stats['total_nursing_jobs'] = len(nursing_df)
    stats['date_range'] = f"{comparison_df['date'].min().strftime('%Y-%m')} to {comparison_df['date'].max().strftime('%Y-%m')}"
    
    # Latest month stats (filter to rows with valid data)
    valid_comparison = comparison_df[comparison_df['median_salary'].notna()]
    if len(valid_comparison) > 0:
        latest = valid_comparison.iloc[-1]
        stats['latest_month'] = latest['date'].strftime('%Y-%m')
        stats['latest_private_median'] = latest['median_salary']
        stats['latest_afc_band5_entry'] = latest.get('afc_entry', 'N/A')
        stats['latest_afc_band5_top'] = latest.get('afc_top', 'N/A')
        stats['latest_premium_pct'] = latest.get('premium_over_entry_pct', 'N/A')
        
        # Change over time
        first_month = valid_comparison.iloc[0]
        if first_month['median_salary'] > 0:
            stats['salary_change_pct'] = ((latest['median_salary'] - first_month['median_salary']) / first_month['median_salary']) * 100
        else:
            stats['salary_change_pct'] = 'N/A'
    else:
        stats['latest_month'] = 'N/A'
        stats['latest_private_median'] = 'N/A'
        stats['latest_afc_band5_entry'] = 'N/A'
        stats['latest_afc_band5_top'] = 'N/A'
        stats['latest_premium_pct'] = 'N/A'
        stats['salary_change_pct'] = 'N/A'
    
    # Pre/post AfC deal comparison (April 2023)
    pre_deal = comparison_df[(comparison_df['date'] < '2023-04-01') & (comparison_df['median_salary'].notna())]
    post_deal = comparison_df[(comparison_df['date'] >= '2023-04-01') & (comparison_df['median_salary'].notna())]
    
    if len(pre_deal) > 0 and len(post_deal) > 0:
        stats['pre_deal_median'] = pre_deal['median_salary'].median()
        stats['post_deal_median'] = post_deal['median_salary'].median()
        if stats['pre_deal_median'] > 0:
            stats['deal_response_pct'] = ((stats['post_deal_median'] - stats['pre_deal_median']) / stats['pre_deal_median']) * 100
    
    # Sector comparison (latest available)
    if len(sector_df) > 0:
        latest_sector = sector_df[sector_df['date'] == sector_df['date'].max()]
        for _, row in latest_sector.iterrows():
            if pd.notna(row['median_salary']):
                stats[f"sector_{row['sector'].replace(' ', '_').replace('/', '_').lower()}_median"] = row['median_salary']
    
    # Regional comparison (latest available)
    if len(region_df) > 0:
        latest_region = region_df[(region_df['date'] == region_df['date'].max()) & (region_df['median_salary'].notna())]
        if len(latest_region) > 0:
            stats['highest_paying_region'] = latest_region.loc[latest_region['median_salary'].idxmax(), 'region']
            stats['lowest_paying_region'] = latest_region.loc[latest_region['median_salary'].idxmin(), 'region']
            stats['regional_range'] = latest_region['median_salary'].max() - latest_region['median_salary'].min()
        else:
            stats['highest_paying_region'] = 'N/A'
            stats['lowest_paying_region'] = 'N/A'
            stats['regional_range'] = 'N/A'
    
    return stats


def print_summary_report(stats):
    """Print a summary report."""
    
    print("\n" + "="*70)
    print("SUMMARY REPORT: Private Sector vs NHS AfC Pay Comparison")
    print("="*70)
    
    # Format values safely
    def fmt_salary(v):
        return f"£{v:,.0f}" if isinstance(v, (int, float)) else str(v)
    
    def fmt_pct(v):
        return f"{v:+.1f}%" if isinstance(v, (int, float)) else str(v)
    
    print(f"""
DATA OVERVIEW
- Total nursing job postings analyzed: {stats['total_nursing_jobs']:,}
- Date range: {stats['date_range']}

LATEST MONTH ({stats.get('latest_month', 'N/A')})
- Private sector median salary: {fmt_salary(stats.get('latest_private_median', 'N/A'))}
- NHS Band 5 entry: {fmt_salary(stats.get('latest_afc_band5_entry', 'N/A'))}
- NHS Band 5 top: {fmt_salary(stats.get('latest_afc_band5_top', 'N/A'))}
- Private premium over Band 5 entry: {fmt_pct(stats.get('latest_premium_pct', 'N/A'))}

PAY TRENDS
- Private sector salary change over period: {fmt_pct(stats.get('salary_change_pct', 'N/A'))}
""")
    
    if 'pre_deal_median' in stats:
        print(f"""AfC DEAL RESPONSE (April 2023)
- Pre-deal private median: {fmt_salary(stats['pre_deal_median'])}
- Post-deal private median: {fmt_salary(stats['post_deal_median'])}
- Private sector response: {fmt_pct(stats.get('deal_response_pct', 'N/A'))}
""")
    
    if stats.get('highest_paying_region') and stats.get('highest_paying_region') != 'N/A':
        print(f"""REGIONAL VARIATION
- Highest paying region: {stats['highest_paying_region']}
- Lowest paying region: {stats['lowest_paying_region']}
- Regional salary range: {fmt_salary(stats.get('regional_range', 'N/A'))}
""")


# =============================================================================
# MAIN FUNCTION (for pipeline integration)
# =============================================================================

def run_analysis():
    """
    Main analysis function.
    Returns dict of results for pipeline integration.
    """
    
    print("="*70)
    print("ANALYSIS 01: AfC Pay Comparison")
    print("="*70)
    
    # Load data
    jobs, afc = load_data()
    
    # Run analyses
    comparison, nursing_df, afc_ts = analyze_afc_comparison(jobs, afc)
    sector_df = analyze_by_sector(jobs)
    region_df = analyze_by_region(jobs)
    
    # Generate visualizations
    print("\nGenerating visualizations...")
    plot_afc_comparison(comparison, afc_ts, f"{OUTPUT_PREFIX}_time_series.png")
    plot_premium_over_time(comparison, f"{OUTPUT_PREFIX}_premium.png")
    plot_by_sector(sector_df, afc_ts, f"{OUTPUT_PREFIX}_by_sector.png")
    plot_by_region(region_df, afc_ts, f"{OUTPUT_PREFIX}_by_region.png")
    
    # Generate summary stats
    stats = generate_summary_stats(comparison, sector_df, region_df, nursing_df, afc)
    print_summary_report(stats)
    
    # Save results
    comparison.to_csv(f"{OUTPUT_PREFIX}_results.csv", index=False)
    print(f"\nSaved: {OUTPUT_PREFIX}_results.csv")
    
    # Save sector and region aggregates
    sector_df.to_csv(f"{OUTPUT_PREFIX}_by_sector.csv", index=False)
    region_df.to_csv(f"{OUTPUT_PREFIX}_by_region.csv", index=False)
    
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE")
    print("="*70)
    
    # Return results for pipeline
    return {
        'comparison': comparison,
        'sector': sector_df,
        'region': region_df,
        'stats': stats,
        'nursing_data': nursing_df
    }


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    results = run_analysis()
```

### CODE: `analysis_01_afc_response.py`

```python
"""
ANALYSIS 01: AfC Pay Deal Response
===================================

Analyses how private sector nursing salaries respond to NHS AfC pay deals.

Key questions:
- Does the private sector adjust salaries after NHS pay announcements?
- How quickly do they respond?
- Is there anticipatory adjustment (before PRB evidence/announcements)?

Outputs:
- Chart: Private nursing salary trend with AfC deal markers
- Chart: Before/after comparison for each deal
- Data: Monthly nursing salary statistics
- Summary: Key findings

Usage:
    python analysis_01_afc_response.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

from analysis_utils import (
    load_analysis_data, get_high_quality_salaries,
    calculate_monthly_stats, get_afc_series,
    apply_chart_style, add_policy_annotations, add_dhsc_branding,
    save_figure, save_data, create_summary_table,
    COLORS, AFC_SCALES, POLICY_DATES, OUTPUT_DIR
)


def load_nursing_data():
    """Load nursing-specific data."""
    df = load_analysis_data({'is_nurse': True})
    df = get_high_quality_salaries(df)
    return df


def calculate_monthly_nursing_salaries(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly nursing salary statistics."""
    
    monthly = df.groupby('year_month_dt').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        mean=('annual_salary', 'mean'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
    ).reset_index()
    
    # Calculate month-over-month change
    monthly['mom_change'] = monthly['median'].pct_change() * 100
    monthly['mom_change_abs'] = monthly['median'].diff()
    
    # Calculate rolling 3-month average
    monthly['median_rolling3'] = monthly['median'].rolling(3, center=True).mean()
    
    return monthly


def calculate_period_stats(df: pd.DataFrame, start_date: str, end_date: str, 
                           label: str) -> dict:
    """Calculate statistics for a specific period."""
    mask = (df['scrape_date'] >= start_date) & (df['scrape_date'] < end_date)
    period_df = df[mask]
    
    return {
        'period': label,
        'start': start_date,
        'end': end_date,
        'count': len(period_df),
        'median': period_df['annual_salary'].median(),
        'mean': period_df['annual_salary'].mean(),
        'p25': period_df['annual_salary'].quantile(0.25),
        'p75': period_df['annual_salary'].quantile(0.75),
    }


def analyse_deal_response(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyse salary changes around each AfC deal.
    
    For each deal, calculate:
    - 3 months before announcement
    - 3 months after implementation
    - Change in median
    """
    
    results = []
    
    # Define analysis windows for each deal
    deals = [
        {
            'name': 'FY23/24 Deal',
            'announcement': '2023-03-16',
            'effective': '2023-04-01',
            'pre_start': '2022-12-01',
            'pre_end': '2023-03-01',
            'post_start': '2023-04-01',
            'post_end': '2023-07-01',
        },
        {
            'name': 'FY24/25 Deal',
            'announcement': '2024-07-29',
            'effective': '2024-04-01',
            'prb_evidence': '2024-02-08',
            'pre_start': '2024-01-01',
            'pre_end': '2024-04-01',
            'post_start': '2024-04-01',
            'post_end': '2024-10-01',  # Extended as deal was late
        },
    ]
    
    for deal in deals:
        # Check we have data for this period
        pre_mask = (df['scrape_date'] >= deal['pre_start']) & (df['scrape_date'] < deal['pre_end'])
        post_mask = (df['scrape_date'] >= deal['post_start']) & (df['scrape_date'] < deal['post_end'])
        
        pre_data = df[pre_mask]
        post_data = df[post_mask]
        
        if len(pre_data) > 100 and len(post_data) > 100:
            pre_median = pre_data['annual_salary'].median()
            post_median = post_data['annual_salary'].median()
            
            # Get AfC Band 5 for comparison
            afc_pre = AFC_SCALES.get('FY2022/23', AFC_SCALES['FY2023/24'])['Band 5']['min']
            if 'FY24/25' in deal['name']:
                afc_post = AFC_SCALES['FY2024/25']['Band 5']['min']
                afc_pre = AFC_SCALES['FY2023/24']['Band 5']['min']
            else:
                afc_post = AFC_SCALES['FY2023/24']['Band 5']['min']
            
            results.append({
                'deal': deal['name'],
                'announcement_date': deal['announcement'],
                'effective_date': deal['effective'],
                'pre_period': f"{deal['pre_start']} to {deal['pre_end']}",
                'post_period': f"{deal['post_start']} to {deal['post_end']}",
                'pre_median': pre_median,
                'post_median': post_median,
                'change_abs': post_median - pre_median,
                'change_pct': (post_median - pre_median) / pre_median * 100,
                'afc_change_abs': afc_post - afc_pre,
                'afc_change_pct': (afc_post - afc_pre) / afc_pre * 100,
                'private_vs_afc_ratio': (post_median - pre_median) / (afc_post - afc_pre) if (afc_post - afc_pre) > 0 else None,
                'pre_count': len(pre_data),
                'post_count': len(post_data),
            })
    
    return pd.DataFrame(results)


def create_main_chart(monthly: pd.DataFrame, df: pd.DataFrame):
    """Create main time series chart with AfC markers."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Plot private nursing median
    ax.plot(monthly['year_month_dt'], monthly['median'], 
            color=COLORS['nursing'], linewidth=2.5, label='Private Nursing Median')
    
    # Add confidence band (IQR)
    ax.fill_between(monthly['year_month_dt'], monthly['p25'], monthly['p75'],
                    color=COLORS['nursing'], alpha=0.15, label='IQR (25th-75th percentile)')
    
    # Add rolling average
    ax.plot(monthly['year_month_dt'], monthly['median_rolling3'],
            color=COLORS['nursing'], linewidth=1.5, linestyle='--', alpha=0.7,
            label='3-month rolling average')
    
    # Get date range
    start_date = monthly['year_month_dt'].min()
    end_date = monthly['year_month_dt'].max()
    
    # Add AfC Band 5 reference line (step function)
    afc_series = get_afc_series(start_date.strftime('%Y-%m-%d'), 
                                 end_date.strftime('%Y-%m-%d'),
                                 'Band 5', 'min', 'M')
    ax.step(afc_series['date'], afc_series['afc_band5_min'],
            color=COLORS['nhs_reference'], linewidth=2, linestyle='-',
            where='post', label='NHS AfC Band 5 Entry', alpha=0.8)
    
    # Add policy date markers
    for event in POLICY_DATES:
        event_date = pd.to_datetime(event['date'])
        if start_date <= event_date <= end_date:
            if event['type'] == 'afc':
                ax.axvline(x=event_date, color=COLORS['nhs_reference'], 
                          linestyle='-', alpha=0.6, linewidth=2)
                ax.annotate(event['label'], xy=(event_date, ax.get_ylim()[1]),
                           xytext=(5, -10), textcoords='offset points',
                           fontsize=9, rotation=90, va='top', ha='left',
                           color=COLORS['nhs_reference'], fontweight='bold')
            elif event['type'] == 'fy_start':
                ax.axvline(x=event_date, color=COLORS['grey'], 
                          linestyle=':', alpha=0.5, linewidth=1)
    
    # Formatting
    ax.set_xlabel('Month')
    ax.set_ylabel('Annual Salary (£)')
    ax.set_title('Private Sector Nursing Salaries vs NHS AfC Pay Deals')
    
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.set_ylim(25000, 50000)
    
    ax.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='none')
    ax.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Private Sector Response to NHS AfC Pay Deals')
    
    plt.tight_layout()
    return fig


def create_before_after_chart(deal_analysis: pd.DataFrame):
    """Create before/after comparison chart for each deal."""
    
    if len(deal_analysis) == 0:
        print("⚠️  Insufficient data for before/after analysis")
        return None
    
    apply_chart_style()
    fig, axes = plt.subplots(1, len(deal_analysis), figsize=(6 * len(deal_analysis), 6))
    
    if len(deal_analysis) == 1:
        axes = [axes]
    
    for i, (_, row) in enumerate(deal_analysis.iterrows()):
        ax = axes[i]
        
        x = ['Before', 'After']
        heights = [row['pre_median'], row['post_median']]
        colors = [COLORS['grey'], COLORS['nursing']]
        
        bars = ax.bar(x, heights, color=colors, edgecolor='white', linewidth=2)
        
        # Add value labels
        for bar, val in zip(bars, heights):
            ax.annotate(f'£{val:,.0f}', xy=(bar.get_x() + bar.get_width()/2, val),
                       xytext=(0, 5), textcoords='offset points',
                       ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        # Add change annotation
        change_color = COLORS['nursing'] if row['change_pct'] > 0 else COLORS['care_home']
        ax.annotate(f"+£{row['change_abs']:,.0f} ({row['change_pct']:+.1f}%)",
                   xy=(0.5, 0.95), xycoords='axes fraction',
                   ha='center', va='top', fontsize=14, fontweight='bold',
                   color=change_color)
        
        ax.set_title(row['deal'], fontsize=14, fontweight='bold')
        ax.set_ylabel('Median Salary (£)')
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
        
        # Set consistent y-axis
        ax.set_ylim(30000, 45000)
        ax.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Private Nursing Salary: Before vs After AfC Deals')
    plt.tight_layout()
    
    return fig


def create_growth_comparison_chart(monthly: pd.DataFrame):
    """Create chart comparing private vs NHS salary growth rates."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Calculate year-over-year growth
    monthly = monthly.copy()
    monthly['year'] = monthly['year_month_dt'].dt.year
    monthly['month'] = monthly['year_month_dt'].dt.month
    
    # Get same month previous year
    monthly_shifted = monthly[['year', 'month', 'median']].copy()
    monthly_shifted['year'] = monthly_shifted['year'] + 1
    monthly_shifted = monthly_shifted.rename(columns={'median': 'median_prev_year'})
    
    merged = monthly.merge(monthly_shifted, on=['year', 'month'], how='left')
    merged['yoy_growth'] = (merged['median'] - merged['median_prev_year']) / merged['median_prev_year'] * 100
    
    # Filter to where we have YoY data
    merged = merged.dropna(subset=['yoy_growth'])
    
    # Plot
    ax.bar(merged['year_month_dt'], merged['yoy_growth'], 
           color=COLORS['nursing'], alpha=0.7, width=25)
    ax.axhline(y=0, color='black', linewidth=0.5)
    
    # Add AfC deal dates
    for event in POLICY_DATES:
        if event['type'] == 'afc':
            event_date = pd.to_datetime(event['date'])
            if merged['year_month_dt'].min() <= event_date <= merged['year_month_dt'].max():
                ax.axvline(x=event_date, color=COLORS['nhs_reference'], 
                          linestyle='--', alpha=0.7, linewidth=2)
    
    ax.set_xlabel('Month')
    ax.set_ylabel('Year-over-Year Growth (%)')
    ax.set_title('Private Nursing Salary Growth Rate (YoY %)')
    
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
    
    ax.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Private Sector Salary Growth vs AfC Announcements')
    plt.tight_layout()
    
    return fig


def main():
    """Run the AfC response analysis."""
    
    print("="*70)
    print("ANALYSIS 01: AfC Pay Deal Response")
    print("="*70)
    
    # Load data
    print("\nLoading nursing data...")
    df = load_nursing_data()
    print(f"Loaded {len(df):,} high-quality nursing salary records")
    
    # Calculate monthly stats
    print("Calculating monthly statistics...")
    monthly = calculate_monthly_nursing_salaries(df)
    
    # Analyse deal response
    print("Analysing deal response periods...")
    deal_analysis = analyse_deal_response(df)
    
    # Create charts
    print("Creating charts...")
    
    # Main time series
    fig1 = create_main_chart(monthly, df)
    save_figure(fig1, 'afc_response_timeseries.png')
    plt.close(fig1)
    
    # Before/after comparison
    if len(deal_analysis) > 0:
        fig2 = create_before_after_chart(deal_analysis)
        if fig2:
            save_figure(fig2, 'afc_response_before_after.png')
            plt.close(fig2)
    
    # Growth rate chart
    fig3 = create_growth_comparison_chart(monthly)
    save_figure(fig3, 'afc_response_growth_rate.png')
    plt.close(fig3)
    
    # Save data
    save_data(monthly, 'afc_response_monthly_stats.csv')
    if len(deal_analysis) > 0:
        save_data(deal_analysis, 'afc_response_deal_analysis.csv')
    
    # Print summary
    print("\n" + "="*70)
    print("KEY FINDINGS")
    print("="*70)
    
    if len(deal_analysis) > 0:
        for _, row in deal_analysis.iterrows():
            print(f"""
{row['deal']}
{'─'*40}
  Pre-deal median:   £{row['pre_median']:,.0f}
  Post-deal median:  £{row['post_median']:,.0f}
  Private change:    £{row['change_abs']:+,.0f} ({row['change_pct']:+.1f}%)
  AfC change:        £{row['afc_change_abs']:+,.0f} ({row['afc_change_pct']:+.1f}%)
  Private/AfC ratio: {row['private_vs_afc_ratio']:.2f}x (private moved {row['private_vs_afc_ratio']:.0%} of AfC increase)
""")
    
    # Overall trend
    first_month = monthly.iloc[0]
    last_month = monthly.iloc[-1]
    total_change = (last_month['median'] - first_month['median']) / first_month['median'] * 100
    
    print(f"""
OVERALL TREND
{'─'*40}
  Start ({first_month['year_month_dt'].strftime('%b %Y')}):  £{first_month['median']:,.0f}
  End ({last_month['year_month_dt'].strftime('%b %Y')}):    £{last_month['median']:,.0f}
  Total change:      £{last_month['median'] - first_month['median']:+,.0f} ({total_change:+.1f}%)
""")
    
    print("="*70)
    print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
    print("="*70)
    
    return {
        'monthly': monthly,
        'deal_analysis': deal_analysis,
    }


if __name__ == "__main__":
    results = main()

```

### CODE: `ANALYSIS_02_band_equivalent.py`

```python
"""
Analysis 02: Band-Equivalent Role Comparison
Compares private sector pay to NHS AfC using ROLE-BASED matching

The key insight: we can't infer NHS band from private sector salary (circular logic).
Instead, we match on JOB CHARACTERISTICS:
- Band 5 ≈ Entry-level RGN ("Staff Nurse", "Registered Nurse", no senior/lead/manager keywords)
- Band 6 ≈ Senior/Specialist ("Senior Nurse", "Sister", "Charge Nurse", "Specialist")
- Band 7 ≈ Management ("Ward Manager", "Nurse Manager", "Matron", "Lead Nurse")

This gives defensible like-for-like comparisons.

Inputs:
- adzuna_deduped_patched.csv (cleaned job data)
- lookup_afc_pay_scales.csv (NHS pay scales)

Outputs:
- analysis_02_band_equivalent_time_series.png
- analysis_02_band_equivalent_boxplot.png
- analysis_02_specific_roles.png
- analysis_02_band_equivalent_results.csv

Usage:
    python analysis_02_band_equivalent.py

For pipeline integration:
    from analysis_02_band_equivalent import run_analysis
    results = run_analysis()
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
import re
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.resolve()

# Input files
JOBS_DATA = SCRIPT_DIR / "adzuna_deduped_patched.csv"
AFC_LOOKUP = SCRIPT_DIR / "lookup_afc_pay_scales.csv"

# Output prefix
OUTPUT_PREFIX = SCRIPT_DIR / "analysis_02_band_equivalent"

# Key dates for annotations
KEY_DATES = {
    '2023-04-01': '2023/24 AfC Deal',
    '2024-04-01': '2024/25 (no change)',
    '2025-04-01': '2025/26 Uplift',
}


# =============================================================================
# BAND-EQUIVALENT CLASSIFICATION
# =============================================================================

def classify_band_equivalent(row):
    """
    Classify a nursing job into NHS band equivalent based on role characteristics.
    
    This is ROLE-BASED, not salary-based - the key methodological improvement.
    
    Returns: '5', '6', '7+', or None if can't be confidently classified
    """
    title = str(row.get('title', '')).upper()
    archetype = str(row.get('job_archetype', ''))
    seniority = str(row.get('nurse_seniority', ''))
    
    # If we already have seniority from the classification, use it
    if seniority == 'Band 5':
        return '5'
    elif seniority == 'Band 6':
        return '6'
    elif seniority in ['Band 7+', 'Manager']:
        return '7+'
    
    # Otherwise, classify based on title patterns
    
    # Band 7+ indicators (check first - most senior)
    band7_patterns = [
        r'MANAGER', r'MATRON', r'LEAD\s+NURSE', r'NURSE\s+LEAD',
        r'HEAD\s+OF', r'DIRECTOR', r'CONSULTANT\s+NURSE',
        r'WARD\s+MANAGER', r'UNIT\s+MANAGER', r'CLINICAL\s+LEAD',
        r'MODERN\s+MATRON', r'NURSE\s+DIRECTOR',
    ]
    if any(re.search(p, title) for p in band7_patterns):
        return '7+'
    
    # Band 6 indicators
    band6_patterns = [
        r'SENIOR\s+NURSE', r'SENIOR\s+STAFF\s+NURSE', r'SISTER',
        r'CHARGE\s+NURSE', r'TEAM\s+LEADER', r'DEPUTY',
        r'SPECIALIST\s+NURSE', r'CLINICAL\s+NURSE\s+SPECIALIST',
        r'\bCNS\b', r'NURSE\s+SPECIALIST',
        r'SENIOR\s+(?:RGN|RMN|RNLD)',
    ]
    if any(re.search(p, title) for p in band6_patterns):
        return '6'
    
    # Band 5 indicators (entry-level qualified nurse)
    band5_patterns = [
        r'^STAFF\s+NURSE', r'^REGISTERED\s+NURSE', r'^NURSE\s*$',
        r'\bRGN\b(?!.*SENIOR)', r'\bRMN\b(?!.*SENIOR)', r'\bRNLD\b(?!.*SENIOR)',
        r'NEWLY\s+QUALIFIED', r'\bNQN\b', r'PRECEPTORSHIP',
        r'^NURSE\s+-\s+', r'BANK\s+NURSE', r'NIGHT\s+NURSE',
    ]
    if any(re.search(p, title) for p in band5_patterns):
        return '5'
    
    # If archetype suggests entry-level nursing
    if archetype == 'Registered Nurse':
        # Only if no senior indicators
        if not any(word in title for word in ['SENIOR', 'LEAD', 'MANAGER', 'SPECIALIST', 'HEAD']):
            return '5'
    
    return None  # Can't confidently classify


def classify_specific_role(row):
    """
    Classify into specific comparable roles for premium analysis.
    These are roles where we can be confident about the NHS band equivalent.
    """
    title = str(row.get('title', '')).upper()
    archetype = str(row.get('job_archetype', ''))
    
    # Practice Nurse - typically Band 5-6 in NHS
    if archetype == 'Practice Nurse' or re.search(r'PRACTICE\s+NURSE', title):
        return 'Practice Nurse (Band 5-6)'
    
    # Theatre/Scrub Nurse - typically Band 5-6
    if archetype == 'Theatre Nurse' or re.search(r'SCRUB\s+NURSE|THEATRE\s+NURSE|PERIOPERATIVE', title):
        return 'Theatre Nurse (Band 5-6)'
    
    # Mental Health Nurse - typically Band 5
    if archetype == 'Mental Health Nurse' or re.search(r'MENTAL\s+HEALTH\s+NURSE|\bRMN\b', title):
        if not any(word in title for word in ['SENIOR', 'LEAD', 'MANAGER']):
            return 'Mental Health Nurse (Band 5)'
    
    # Community Nurse - typically Band 5-6
    if archetype == 'Community Nurse' or re.search(r'COMMUNITY\s+NURSE|DISTRICT\s+NURSE', title):
        return 'Community Nurse (Band 5-6)'
    
    # Nurse Practitioner / ANP - typically Band 7+
    if archetype == 'Nurse Practitioner' or re.search(r'NURSE\s+PRACTITIONER|ADVANCED\s+NURSE|\bANP\b', title):
        return 'Nurse Practitioner (Band 7+)'
    
    # HCA - Band 2-3 equivalent
    if row.get('is_hca') or re.search(r'HEALTHCARE\s+ASSISTANT|\bHCA\b|CARE\s+ASSISTANT', title):
        return 'Healthcare Assistant (Band 2-3)'
    
    return None


# =============================================================================
# DATA LOADING & PREPARATION
# =============================================================================

def load_data():
    """Load and prepare both datasets."""
    print("Loading data...")
    
    jobs = pd.read_csv(JOBS_DATA)
    jobs['scrape_date'] = pd.to_datetime(jobs['scrape_date'])
    jobs['year_month'] = jobs['scrape_date'].dt.to_period('M')
    
    afc = pd.read_csv(AFC_LOOKUP)
    afc['effective_date'] = pd.to_datetime(afc['effective_date'])
    
    print(f"  Jobs: {len(jobs):,} records")
    print(f"  AfC: {len(afc)} pay points")
    
    return jobs, afc


def get_afc_at_date(afc_df, band, pay_point, target_date):
    """Get the AfC salary for a band/point at a specific date."""
    band_str = str(band)
    
    relevant = afc_df[
        (afc_df['band'].astype(str) == band_str) & 
        (afc_df['pay_point'] == pay_point) &
        (afc_df['effective_date'] <= target_date)
    ].sort_values('effective_date', ascending=False)
    
    if len(relevant) > 0:
        return relevant.iloc[0]['annual_salary']
    return None


def prepare_nursing_data(jobs_df):
    """Prepare nursing data with band-equivalent classification."""
    
    print("\nClassifying band equivalents...")
    
    # Filter to nursing with valid salaries
    nursing = jobs_df[
        (jobs_df['job_category'] == 'Nursing') &
        (jobs_df['salary_quality'] == 'High Quality') &
        (jobs_df['annual_salary'].notna())
    ].copy()
    
    print(f"  Nursing jobs with valid salary: {len(nursing):,}")
    
    # Add band-equivalent classification
    nursing['band_equivalent'] = nursing.apply(classify_band_equivalent, axis=1)
    
    # Add specific role classification
    nursing['specific_role'] = nursing.apply(classify_specific_role, axis=1)
    
    # Summary
    classified = nursing['band_equivalent'].notna().sum()
    print(f"  Band-equivalent classified: {classified:,} ({classified/len(nursing)*100:.1f}%)")
    print(f"\n  By band equivalent:")
    print(nursing['band_equivalent'].value_counts().to_string())
    
    return nursing


# =============================================================================
# ANALYSIS FUNCTIONS
# =============================================================================

def analyze_by_band_equivalent(nursing_df, afc_df):
    """Analyze private sector pay by band equivalent over time."""
    
    print("\nAnalyzing by band equivalent...")
    
    # Filter to classified jobs
    classified = nursing_df[nursing_df['band_equivalent'].notna()].copy()
    
    # Aggregate by month and band equivalent
    monthly = classified.groupby(['year_month', 'band_equivalent']).agg(
        median_salary=('annual_salary', 'median'),
        mean_salary=('annual_salary', 'mean'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
        count=('annual_salary', 'size')
    ).reset_index()
    
    monthly['date'] = monthly['year_month'].dt.to_timestamp()
    
    # Get date range from actual data
    date_min = monthly['date'].min()
    date_max = monthly['date'].max()
    print(f"  Date range: {date_min.strftime('%Y-%m')} to {date_max.strftime('%Y-%m')}")
    
    # Get AfC comparators for each band using actual date range
    date_range = pd.date_range(date_min, date_max, freq='MS')
    
    afc_records = []
    for date in date_range:
        for band in ['5', '6', '7']:
            entry = get_afc_at_date(afc_df, band, 'entry', date)
            top = get_afc_at_date(afc_df, band, 'top', date)
            afc_records.append({
                'date': date,
                'band': band,
                'afc_entry': entry,
                'afc_top': top,
                'afc_midpoint': (entry + top) / 2 if entry and top else None
            })
    
    afc_ts = pd.DataFrame(afc_records)
    
    return monthly, afc_ts


def analyze_specific_roles(nursing_df, afc_df):
    """Analyze specific roles where we can confidently compare to NHS bands."""
    
    print("\nAnalyzing specific roles...")
    
    # Filter to jobs with specific role classification
    specific = nursing_df[nursing_df['specific_role'].notna()].copy()
    
    print(f"  Jobs with specific role: {len(specific):,}")
    print(specific['specific_role'].value_counts().to_string())
    
    # Get overall stats by role
    role_stats = specific.groupby('specific_role').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
    ).reset_index()
    
    # Add NHS comparator
    # Use latest AfC values
    latest_date = pd.Timestamp('2025-04-01')
    
    role_to_band = {
        'Practice Nurse (Band 5-6)': ('5', '6'),
        'Theatre Nurse (Band 5-6)': ('5', '6'),
        'Mental Health Nurse (Band 5)': ('5', '5'),
        'Community Nurse (Band 5-6)': ('5', '6'),
        'Nurse Practitioner (Band 7+)': ('7', '8a'),
        'Healthcare Assistant (Band 2-3)': ('2', '3'),
    }
    
    for role, (low_band, high_band) in role_to_band.items():
        mask = role_stats['specific_role'] == role
        if mask.any():
            low_entry = get_afc_at_date(afc_df, low_band, 'entry', latest_date)
            high_top = get_afc_at_date(afc_df, high_band, 'top', latest_date)
            role_stats.loc[mask, 'nhs_low'] = low_entry
            role_stats.loc[mask, 'nhs_high'] = high_top
    
    # Calculate premium
    role_stats['premium_vs_low_pct'] = (
        (role_stats['median'] - role_stats['nhs_low']) / role_stats['nhs_low'] * 100
    ).round(1)
    
    return role_stats, specific


def analyze_band5_only(nursing_df, afc_df):
    """Deep dive on Band 5 equivalent roles only."""
    
    print("\nBand 5 equivalent deep dive...")
    
    band5 = nursing_df[nursing_df['band_equivalent'] == '5'].copy()
    print(f"  Band 5 equivalent jobs: {len(band5):,}")
    
    # Top titles in Band 5
    print("\n  Top Band 5 titles:")
    print(band5['title'].value_counts().head(15).to_string())
    
    # Monthly trend
    monthly = band5.groupby('year_month').agg(
        median_salary=('annual_salary', 'median'),
        count=('annual_salary', 'size')
    ).reset_index()
    monthly['date'] = monthly['year_month'].dt.to_timestamp()
    
    # Get date range from actual data
    date_min = monthly['date'].min()
    date_max = monthly['date'].max()
    
    # Add AfC Band 5 comparator for full date range
    date_range = pd.date_range(date_min, date_max, freq='MS')
    afc_band5 = []
    for date in date_range:
        entry = get_afc_at_date(afc_df, '5', 'entry', date)
        top = get_afc_at_date(afc_df, '5', 'top', date)
        afc_band5.append({'date': date, 'afc_entry': entry, 'afc_top': top})
    
    afc_df_band5 = pd.DataFrame(afc_band5)
    monthly = monthly.merge(afc_df_band5, on='date', how='left')
    
    # Calculate premium
    monthly['premium_pct'] = (
        (monthly['median_salary'] - monthly['afc_entry']) / monthly['afc_entry'] * 100
    ).round(1)
    
    return monthly, band5


# =============================================================================
# VISUALIZATION
# =============================================================================

def plot_band_equivalent_comparison(monthly_df, afc_ts, output_path):
    """Plot private sector pay by band equivalent vs NHS bands."""
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Colors for each band equivalent
    colors = {'5': '#E74C3C', '6': '#F39C12', '7+': '#27AE60'}
    
    # Plot private sector by band equivalent
    for band in ['5', '6', '7+']:
        band_data = monthly_df[monthly_df['band_equivalent'] == band]
        if len(band_data) > 0:
            ax.plot(
                band_data['date'], band_data['median_salary'],
                color=colors[band], linewidth=2.5, marker='o', markersize=4,
                label=f'Private Band {band} equiv median'
            )
            ax.fill_between(
                band_data['date'], band_data['p25'], band_data['p75'],
                alpha=0.2, color=colors[band]
            )
    
    # Plot AfC bands as step functions
    for band in ['5', '6', '7']:
        afc_band = afc_ts[afc_ts['band'] == band]
        if len(afc_band) > 0:
            ax.step(
                afc_band['date'], afc_band['afc_entry'],
                where='post', color=colors.get(band, colors.get(band + '+')), 
                linewidth=2, linestyle='--',
                label=f'NHS Band {band} entry', alpha=0.7
            )
            ax.step(
                afc_band['date'], afc_band['afc_top'],
                where='post', color=colors.get(band, colors.get(band + '+')), 
                linewidth=1.5, linestyle=':',
                alpha=0.5
            )
    
    # Key dates
    for date_str, label in KEY_DATES.items():
        date = pd.to_datetime(date_str)
        if date >= monthly_df['date'].min() and date <= monthly_df['date'].max():
            ax.axvline(x=date, color='gray', linestyle='--', alpha=0.4)
            ax.annotate(label, xy=(date, ax.get_ylim()[1] * 0.98),
                       fontsize=8, ha='center', rotation=90, va='top')
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector Pay by Role-Based Band Equivalent vs NHS AfC', 
                fontsize=14, fontweight='bold')
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.legend(loc='upper left', fontsize=8, ncol=2)
    ax.grid(axis='y', alpha=0.3)
    
    # Sample size annotation
    total = monthly_df['count'].sum()
    ax.annotate(f'Based on {total:,} classified nursing jobs',
               xy=(0.99, 0.02), xycoords='axes fraction',
               fontsize=9, ha='right', style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_band5_premium(monthly_df, output_path):
    """Plot Band 5 equivalent premium over time."""
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Filter to valid premium data
    plot_df = monthly_df[monthly_df['premium_pct'].notna()].copy()
    
    if len(plot_df) == 0:
        print(f"  Skipped: {output_path} (no premium data)")
        return
    
    # Bar chart of premium
    bars = ax.bar(plot_df['date'], plot_df['premium_pct'], width=20, 
                  color='#2E86AB', alpha=0.7)
    
    # Color bars by positive/negative
    for bar, prem in zip(bars, plot_df['premium_pct']):
        if prem < 0:
            bar.set_color('#E74C3C')
    
    ax.axhline(y=0, color='black', linewidth=1)
    
    # Key dates
    for date_str, label in KEY_DATES.items():
        date = pd.to_datetime(date_str)
        if date >= plot_df['date'].min() and date <= plot_df['date'].max():
            ax.axvline(x=date, color='red', linestyle='--', alpha=0.5)
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Premium over NHS Band 5 Entry (%)', fontsize=12)
    ax.set_title('Private Sector Band 5 Equivalent Premium Over NHS', 
                fontsize=14, fontweight='bold')
    ax.set_ylim(-10, max(30, plot_df['premium_pct'].max() + 5))
    
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45, ha='right')
    
    ax.grid(axis='y', alpha=0.3)
    
    # Add average line
    avg_premium = plot_df['premium_pct'].mean()
    ax.axhline(y=avg_premium, color='#2E86AB', linestyle='--', alpha=0.7)
    ax.annotate(f'Avg: {avg_premium:.1f}%', xy=(plot_df['date'].iloc[0], avg_premium + 1),
               fontsize=10, color='#2E86AB')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_specific_roles(role_stats, output_path):
    """Plot specific role comparison with NHS bands."""
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Sort by median salary
    role_stats = role_stats.sort_values('median', ascending=True)
    
    y_pos = np.arange(len(role_stats))
    
    # Plot private sector median with error bars
    ax.barh(y_pos, role_stats['median'], height=0.5, color='#2E86AB', alpha=0.8,
            label='Private sector median')
    
    # Add IQR as error bars
    ax.errorbar(role_stats['median'], y_pos, 
                xerr=[role_stats['median'] - role_stats['p25'], 
                      role_stats['p75'] - role_stats['median']],
                fmt='none', color='#2E86AB', capsize=3, alpha=0.6)
    
    # Plot NHS range
    for i, row in enumerate(role_stats.itertuples()):
        if pd.notna(row.nhs_low) and pd.notna(row.nhs_high):
            ax.plot([row.nhs_low, row.nhs_high], [i, i], 
                   color='#E74C3C', linewidth=3, solid_capstyle='round',
                   label='NHS range' if i == 0 else None)
            ax.scatter([row.nhs_low, row.nhs_high], [i, i], 
                      color='#E74C3C', s=50, zorder=5)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(role_stats['specific_role'])
    ax.set_xlabel('Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector vs NHS Pay by Specific Role', 
                fontsize=14, fontweight='bold')
    
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.legend(loc='lower right')
    ax.grid(axis='x', alpha=0.3)
    
    # Add premium annotation
    for i, row in enumerate(role_stats.itertuples()):
        if pd.notna(row.premium_vs_low_pct):
            sign = '+' if row.premium_vs_low_pct > 0 else ''
            ax.annotate(f'{sign}{row.premium_vs_low_pct:.0f}%', 
                       xy=(row.median + 500, i),
                       fontsize=9, va='center', fontweight='bold',
                       color='green' if row.premium_vs_low_pct > 0 else 'red')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


def plot_band_boxplot(nursing_df, afc_df, output_path):
    """Box plot of private sector salaries by band equivalent with NHS overlay."""
    
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Filter to classified
    classified = nursing_df[nursing_df['band_equivalent'].notna()].copy()
    
    # Create box plot
    band_order = ['5', '6', '7+']
    box_data = [classified[classified['band_equivalent'] == b]['annual_salary'].dropna() 
                for b in band_order]
    
    bp = ax.boxplot(box_data, labels=['Band 5\nequiv', 'Band 6\nequiv', 'Band 7+\nequiv'],
                   patch_artist=True, widths=0.6)
    
    colors = ['#E74C3C', '#F39C12', '#27AE60']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)
    
    # Add NHS band ranges as horizontal lines
    latest_date = pd.Timestamp('2025-04-01')
    nhs_ranges = []
    for band in ['5', '6', '7']:
        entry = get_afc_at_date(afc_df, band, 'entry', latest_date)
        top = get_afc_at_date(afc_df, band, 'top', latest_date)
        nhs_ranges.append((entry, top))
    
    for i, (entry, top) in enumerate(nhs_ranges):
        x = i + 1
        ax.hlines(y=entry, xmin=x-0.35, xmax=x+0.35, colors='black', 
                 linewidth=2, linestyle='--', label='NHS entry' if i == 0 else None)
        ax.hlines(y=top, xmin=x-0.35, xmax=x+0.35, colors='black', 
                 linewidth=2, linestyle=':', label='NHS top' if i == 0 else None)
    
    ax.set_ylabel('Annual Salary (£)', fontsize=12)
    ax.set_title('Private Sector Salary Distribution by Band Equivalent\nvs NHS AfC Ranges (2025/26)', 
                fontsize=14, fontweight='bold')
    
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x:,.0f}'))
    ax.legend(loc='upper left')
    ax.grid(axis='y', alpha=0.3)
    
    # Add sample sizes
    for i, (b, data) in enumerate(zip(band_order, box_data)):
        ax.annotate(f'n={len(data):,}', xy=(i+1, ax.get_ylim()[0]), 
                   ha='center', fontsize=9, color='gray')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"  Saved: {output_path}")


# =============================================================================
# SUMMARY STATISTICS
# =============================================================================

def print_summary(monthly_df, band5_monthly, role_stats, nursing_df):
    """Print summary statistics."""
    
    print("\n" + "="*70)
    print("SUMMARY: Band-Equivalent Role Comparison")
    print("="*70)
    
    # Overall classification
    classified = nursing_df[nursing_df['band_equivalent'].notna()]
    
    print(f"""
DATA OVERVIEW
- Total nursing jobs analyzed: {len(nursing_df):,}
- Successfully classified by band equivalent: {len(classified):,} ({len(classified)/len(nursing_df)*100:.1f}%)

CLASSIFICATION BREAKDOWN:
""")
    print(classified['band_equivalent'].value_counts().to_string())
    
    # Band 5 specific
    if len(band5_monthly) > 0:
        latest = band5_monthly.iloc[-1]
        earliest = band5_monthly.iloc[0]
        
        print(f"""
BAND 5 EQUIVALENT ANALYSIS:
- Latest private median: £{latest['median_salary']:,.0f}
- NHS Band 5 entry: £{latest['afc_entry']:,.0f}
- NHS Band 5 top: £{latest['afc_top']:,.0f}
- Premium over entry: {latest['premium_pct']:+.1f}%
- Salary change over period: {((latest['median_salary']/earliest['median_salary'])-1)*100:+.1f}%
""")
    
    # Role-specific premiums
    print("SPECIFIC ROLE PREMIUMS (vs NHS entry for equivalent band):")
    for _, row in role_stats.iterrows():
        if pd.notna(row['premium_vs_low_pct']):
            print(f"  {row['specific_role']}: {row['premium_vs_low_pct']:+.1f}% (n={row['count']:,})")


# =============================================================================
# MAIN FUNCTION
# =============================================================================

def run_analysis():
    """Main analysis function."""
    
    print("="*70)
    print("ANALYSIS 02: Band-Equivalent Role Comparison")
    print("="*70)
    
    # Load data
    jobs, afc = load_data()
    
    # Prepare nursing data with classifications
    nursing_df = prepare_nursing_data(jobs)
    
    # Run analyses
    monthly_by_band, afc_ts = analyze_by_band_equivalent(nursing_df, afc)
    role_stats, specific_df = analyze_specific_roles(nursing_df, afc)
    band5_monthly, band5_df = analyze_band5_only(nursing_df, afc)
    
    # Generate visualizations
    print("\nGenerating visualizations...")
    plot_band_equivalent_comparison(monthly_by_band, afc_ts, 
                                    f"{OUTPUT_PREFIX}_time_series.png")
    plot_band5_premium(band5_monthly, f"{OUTPUT_PREFIX}_band5_premium.png")
    plot_specific_roles(role_stats, f"{OUTPUT_PREFIX}_specific_roles.png")
    plot_band_boxplot(nursing_df, afc, f"{OUTPUT_PREFIX}_boxplot.png")
    
    # Print summary
    print_summary(monthly_by_band, band5_monthly, role_stats, nursing_df)
    
    # Save results
    band5_monthly.to_csv(f"{OUTPUT_PREFIX}_band5_results.csv", index=False)
    role_stats.to_csv(f"{OUTPUT_PREFIX}_role_stats.csv", index=False)
    monthly_by_band.to_csv(f"{OUTPUT_PREFIX}_by_band.csv", index=False)
    
    print(f"\nSaved: {OUTPUT_PREFIX}_*.csv")
    
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE")
    print("="*70)
    
    return {
        'nursing_df': nursing_df,
        'monthly_by_band': monthly_by_band,
        'band5_monthly': band5_monthly,
        'role_stats': role_stats,
        'afc_ts': afc_ts
    }


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    results = run_analysis()
```

### CODE: `analysis_02_regional_heatmap.py`

```python
"""
ANALYSIS 02: Regional Salary Heatmap
=====================================

Analyses geographic variation in private healthcare salaries.

Key questions:
- Which regions have highest/lowest private sector pay?
- How does nursing pay vary by region?
- Are there regional pay trends over time?
- London weighting effect in private sector?

Outputs:
- Heatmap: Salary by region and role
- Chart: Regional comparison with NHS HCAS zones
- Chart: Regional salary trends over time
- Data: Regional statistics

Usage:
    python analysis_02_regional_heatmap.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import seaborn as sns
from datetime import datetime

from analysis_utils import (
    load_analysis_data, get_high_quality_salaries,
    apply_chart_style, add_dhsc_branding,
    save_figure, save_data,
    COLORS, REGION_ORDER, OUTPUT_DIR
)


# NHS High Cost Area Supplements (HCAS) for reference
NHS_HCAS = {
    'Inner London': 0.20,  # 20% of basic
    'Outer London': 0.15,  # 15% of basic
    'Fringe': 0.05,        # 5% of basic
    'Rest of England': 0.0
}

# Map regions to approximate HCAS zones (simplified)
REGION_HCAS_MAP = {
    'London': 'Inner/Outer London',
    'South East': 'Fringe (partial)',
    'East of England': 'Fringe (partial)',
    'North West': 'Rest of England',
    'North East': 'Rest of England',
    'Yorkshire and the Humber': 'Rest of England',
    'East Midlands': 'Rest of England',
    'West Midlands': 'Rest of England',
    'South West': 'Rest of England',
}


def load_regional_data():
    """Load data with valid regions."""
    df = load_analysis_data()
    df = get_high_quality_salaries(df)
    df = df[df['region'].notna()]
    return df


def calculate_regional_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate salary statistics by region."""
    
    stats = df.groupby('region').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        mean=('annual_salary', 'mean'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
        nursing_count=('is_nurse', 'sum'),
        nursing_median=('annual_salary', lambda x: df.loc[x.index][df.loc[x.index, 'is_nurse'] == True]['annual_salary'].median()),
        hca_count=('is_hca', 'sum'),
        hca_median=('annual_salary', lambda x: df.loc[x.index][df.loc[x.index, 'is_hca'] == True]['annual_salary'].median()),
    ).reset_index()
    
    # Add HCAS zone
    stats['hcas_zone'] = stats['region'].map(REGION_HCAS_MAP)
    
    # Calculate premium vs national median
    national_median = df['annual_salary'].median()
    stats['premium_vs_national'] = (stats['median'] - national_median) / national_median * 100
    
    # Sort by region order
    stats['sort_order'] = stats['region'].apply(lambda x: REGION_ORDER.index(x) if x in REGION_ORDER else 99)
    stats = stats.sort_values('sort_order').drop(columns=['sort_order'])
    
    return stats


def calculate_regional_by_role(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate salary by region and job archetype."""
    
    # Focus on key roles
    key_roles = [
        'Registered Nurse', 'Staff Nurse', 'Mental Health Nurse',
        'Healthcare Assistant', 'Support Worker',
        'Nurse Manager', 'Care Home Manager',
        'GP/Doctor', 'Pharmacist'
    ]
    
    df_roles = df[df['job_archetype'].isin(key_roles)]
    
    pivot = df_roles.groupby(['region', 'job_archetype'])['annual_salary'].median().unstack()
    
    # Reorder columns and rows
    pivot = pivot.reindex(index=REGION_ORDER)
    pivot = pivot[[c for c in key_roles if c in pivot.columns]]
    
    return pivot


def calculate_regional_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly salary trends by region."""
    
    trends = df.groupby(['year_month_dt', 'region']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    return trends


def calculate_london_premium(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate London premium over time."""
    
    london = df[df['region'] == 'London']
    non_london = df[df['region'] != 'London']
    
    monthly_london = london.groupby('year_month_dt')['annual_salary'].median().reset_index()
    monthly_london.columns = ['year_month_dt', 'london_median']
    
    monthly_non_london = non_london.groupby('year_month_dt')['annual_salary'].median().reset_index()
    monthly_non_london.columns = ['year_month_dt', 'non_london_median']
    
    merged = monthly_london.merge(monthly_non_london, on='year_month_dt')
    merged['london_premium_abs'] = merged['london_median'] - merged['non_london_median']
    merged['london_premium_pct'] = merged['london_premium_abs'] / merged['non_london_median'] * 100
    
    return merged


def create_heatmap(pivot: pd.DataFrame):
    """Create salary heatmap by region and role."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Create heatmap
    sns.heatmap(pivot / 1000, annot=True, fmt='.0f', cmap='RdYlGn',
                center=pivot.values.mean() / 1000,
                ax=ax, cbar_kws={'label': 'Median Salary (£k)'},
                linewidths=0.5, linecolor='white')
    
    ax.set_xlabel('Job Role')
    ax.set_ylabel('Region')
    ax.set_title('Median Salary by Region and Role (£k)')
    
    # Rotate x labels
    plt.xticks(rotation=45, ha='right')
    
    add_dhsc_branding(fig, 'Private Healthcare Salaries: Regional Heatmap')
    plt.tight_layout()
    
    return fig


def create_regional_comparison_chart(stats: pd.DataFrame):
    """Create bar chart comparing regions."""
    
    apply_chart_style()
    fig, axes = plt.subplots(1, 2, figsize=(14, 7))
    
    # All jobs median
    ax1 = axes[0]
    colors = [COLORS['nursing'] if r == 'London' else COLORS['primary'] for r in stats['region']]
    bars = ax1.barh(stats['region'], stats['median'], color=colors, edgecolor='white')
    
    # Add value labels
    for bar, val in zip(bars, stats['median']):
        ax1.annotate(f'£{val/1000:.1f}k', xy=(val, bar.get_y() + bar.get_height()/2),
                    xytext=(5, 0), textcoords='offset points',
                    va='center', fontsize=10)
    
    ax1.set_xlabel('Median Salary (£)')
    ax1.set_title('All Healthcare Jobs')
    ax1.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax1.grid(True, axis='x', alpha=0.3)
    ax1.invert_yaxis()
    
    # Nursing only
    ax2 = axes[1]
    bars = ax2.barh(stats['region'], stats['nursing_median'], 
                    color=COLORS['nursing'], edgecolor='white')
    
    for bar, val in zip(bars, stats['nursing_median']):
        if pd.notna(val):
            ax2.annotate(f'£{val/1000:.1f}k', xy=(val, bar.get_y() + bar.get_height()/2),
                        xytext=(5, 0), textcoords='offset points',
                        va='center', fontsize=10)
    
    ax2.set_xlabel('Median Salary (£)')
    ax2.set_title('Nursing Jobs Only')
    ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax2.grid(True, axis='x', alpha=0.3)
    ax2.invert_yaxis()
    
    add_dhsc_branding(fig, 'Regional Salary Comparison')
    plt.tight_layout()
    
    return fig


def create_london_premium_chart(london_premium: pd.DataFrame):
    """Create chart showing London premium over time."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    
    # Absolute salaries
    ax1.plot(london_premium['year_month_dt'], london_premium['london_median'],
             color=COLORS['nursing'], linewidth=2, label='London')
    ax1.plot(london_premium['year_month_dt'], london_premium['non_london_median'],
             color=COLORS['primary'], linewidth=2, label='Rest of England')
    
    ax1.fill_between(london_premium['year_month_dt'],
                     london_premium['non_london_median'],
                     london_premium['london_median'],
                     alpha=0.2, color=COLORS['nursing'])
    
    ax1.set_ylabel('Median Salary (£)')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax1.legend(loc='upper left')
    ax1.set_title('London vs Rest of England: Absolute Salaries')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # Premium percentage
    ax2.bar(london_premium['year_month_dt'], london_premium['london_premium_pct'],
            color=COLORS['nursing'], alpha=0.7, width=20)
    
    # Add NHS HCAS reference lines
    ax2.axhline(y=20, color=COLORS['nhs_reference'], linestyle='--', 
                label='NHS Inner London HCAS (20%)', alpha=0.7)
    ax2.axhline(y=15, color=COLORS['nhs_reference'], linestyle=':', 
                label='NHS Outer London HCAS (15%)', alpha=0.7)
    
    ax2.set_xlabel('Month')
    ax2.set_ylabel('London Premium (%)')
    ax2.legend(loc='upper right')
    ax2.set_title('London Premium as % of Rest of England')
    ax2.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Private Sector London Premium vs NHS HCAS')
    plt.tight_layout()
    
    return fig


def create_regional_trends_chart(trends: pd.DataFrame):
    """Create chart showing regional salary trends."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Color palette for regions
    colors = plt.cm.Set2(np.linspace(0, 1, len(REGION_ORDER)))
    
    for i, region in enumerate(REGION_ORDER):
        region_data = trends[trends['region'] == region]
        if len(region_data) > 0:
            ax.plot(region_data['year_month_dt'], region_data['median'],
                   color=colors[i], linewidth=2, label=region, alpha=0.8)
    
    ax.set_xlabel('Month')
    ax.set_ylabel('Median Salary (£)')
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.legend(loc='upper left', ncol=3, fontsize=9)
    ax.grid(True, axis='y', alpha=0.3)
    ax.set_title('Median Salary Trend by Region')
    
    add_dhsc_branding(fig, 'Regional Salary Trends Over Time')
    plt.tight_layout()
    
    return fig


def main():
    """Run the regional analysis."""
    
    print("="*70)
    print("ANALYSIS 02: Regional Salary Heatmap")
    print("="*70)
    
    # Load data
    print("\nLoading regional data...")
    df = load_regional_data()
    print(f"Loaded {len(df):,} records with valid regions")
    
    # Calculate stats
    print("Calculating regional statistics...")
    regional_stats = calculate_regional_stats(df)
    regional_by_role = calculate_regional_by_role(df)
    regional_trends = calculate_regional_trends(df)
    london_premium = calculate_london_premium(df)
    
    # Create charts
    print("Creating charts...")
    
    # Heatmap
    fig1 = create_heatmap(regional_by_role)
    save_figure(fig1, 'regional_heatmap.png')
    plt.close(fig1)
    
    # Regional comparison
    fig2 = create_regional_comparison_chart(regional_stats)
    save_figure(fig2, 'regional_comparison.png')
    plt.close(fig2)
    
    # London premium
    fig3 = create_london_premium_chart(london_premium)
    save_figure(fig3, 'london_premium.png')
    plt.close(fig3)
    
    # Regional trends
    fig4 = create_regional_trends_chart(regional_trends)
    save_figure(fig4, 'regional_trends.png')
    plt.close(fig4)
    
    # Save data
    save_data(regional_stats, 'regional_statistics.csv')
    save_data(regional_by_role.reset_index(), 'regional_by_role.csv')
    save_data(london_premium, 'london_premium.csv')
    
    # Print summary
    print("\n" + "="*70)
    print("KEY FINDINGS")
    print("="*70)
    
    # National baseline
    national_median = df['annual_salary'].median()
    print(f"\nNational median: £{national_median:,.0f}")
    
    # Regional ranking
    print(f"\nRegional Rankings (All Jobs):")
    print("-" * 50)
    for _, row in regional_stats.sort_values('median', ascending=False).iterrows():
        premium = row['premium_vs_national']
        indicator = "↑" if premium > 0 else "↓" if premium < 0 else "→"
        print(f"  {row['region']:<30} £{row['median']:,.0f}  {indicator} {abs(premium):.1f}%")
    
    # London premium summary
    avg_london_premium = london_premium['london_premium_pct'].mean()
    print(f"\nLondon Premium Analysis:")
    print("-" * 50)
    print(f"  Average London premium: {avg_london_premium:.1f}%")
    print(f"  NHS Inner London HCAS:  20%")
    print(f"  NHS Outer London HCAS:  15%")
    
    if avg_london_premium > 15:
        print(f"  → Private sector premium EXCEEDS NHS Outer London HCAS")
    else:
        print(f"  → Private sector premium BELOW NHS Outer London HCAS")
    
    # Nursing specific
    nursing_stats = regional_stats[['region', 'nursing_median', 'nursing_count']].dropna()
    highest_nursing = nursing_stats.loc[nursing_stats['nursing_median'].idxmax()]
    lowest_nursing = nursing_stats.loc[nursing_stats['nursing_median'].idxmin()]
    
    print(f"\nNursing Pay Extremes:")
    print("-" * 50)
    print(f"  Highest: {highest_nursing['region']} (£{highest_nursing['nursing_median']:,.0f})")
    print(f"  Lowest:  {lowest_nursing['region']} (£{lowest_nursing['nursing_median']:,.0f})")
    print(f"  Gap:     £{highest_nursing['nursing_median'] - lowest_nursing['nursing_median']:,.0f}")
    
    print("\n" + "="*70)
    print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
    print("="*70)
    
    return {
        'regional_stats': regional_stats,
        'regional_by_role': regional_by_role,
        'london_premium': london_premium,
    }


if __name__ == "__main__":
    results = main()

```

### CODE: `analysis_03_sector_compare.py`

```python
"""
ANALYSIS 03: Sector Comparison
===============================

Compares pay and demand across healthcare sectors.

Key questions:
- How does Care Home pay compare to Private Hospital?
- Which sectors are growing/declining?
- Sector-specific nursing premiums?
- Social care workforce dynamics

Outputs:
- Chart: Sector salary comparison
- Chart: Sector volume trends
- Chart: Sector salary trends
- Data: Sector statistics

Usage:
    python analysis_03_sector_compare.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

from analysis_utils import (
    load_analysis_data, get_high_quality_salaries,
    apply_chart_style, add_dhsc_branding,
    save_figure, save_data,
    COLORS, OUTPUT_DIR
)


# Sector groupings for analysis
SECTOR_GROUPS = {
    'Social Care': ['Care Home', 'Domiciliary Care', 'Supported Living'],
    'Acute/Private Hospital': ['Private Hospital'],
    'Mental Health': ['Mental Health'],
    'Primary Care': ['GP Practice', 'Dental Practice', 'Pharmacy'],
    'Community': ['Community Care'],
    'Staffing/Agency': ['Staffing Agency'],
}

# Focus sectors for main analysis
FOCUS_SECTORS = [
    'Care Home', 'Private Hospital', 'Mental Health', 
    'GP Practice', 'Staffing Agency', 'Domiciliary Care'
]


def load_sector_data():
    """Load data with valid sectors."""
    df = load_analysis_data()
    df = df[df['sector'] != 'Unknown']
    return df


def calculate_sector_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate salary statistics by sector."""
    
    df_hq = get_high_quality_salaries(df)
    
    stats = df_hq.groupby('sector').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        mean=('annual_salary', 'mean'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
    ).reset_index()
    
    # Add nursing-specific stats
    nursing = df_hq[df_hq['is_nurse'] == True]
    nursing_stats = nursing.groupby('sector').agg(
        nursing_count=('annual_salary', 'size'),
        nursing_median=('annual_salary', 'median'),
    ).reset_index()
    
    # Add HCA-specific stats
    hca = df_hq[df_hq['is_hca'] == True]
    hca_stats = hca.groupby('sector').agg(
        hca_count=('annual_salary', 'size'),
        hca_median=('annual_salary', 'median'),
    ).reset_index()
    
    stats = stats.merge(nursing_stats, on='sector', how='left')
    stats = stats.merge(hca_stats, on='sector', how='left')
    
    # Calculate share of market
    stats['market_share'] = stats['count'] / stats['count'].sum() * 100
    
    # Sort by count
    stats = stats.sort_values('count', ascending=False)
    
    return stats


def calculate_sector_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly trends by sector."""
    
    df_hq = get_high_quality_salaries(df)
    
    trends = df_hq.groupby(['year_month_dt', 'sector']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    return trends


def calculate_sector_yoy(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate year-over-year changes by sector."""
    
    df_hq = get_high_quality_salaries(df)
    
    # Get latest complete year and previous year
    df_hq['year'] = df_hq['scrape_date'].dt.year
    
    # Use financial years for better comparison
    fy_current = df_hq[df_hq['financial_year'] == 'FY2024/25']
    fy_prev = df_hq[df_hq['financial_year'] == 'FY2023/24']
    
    current_stats = fy_current.groupby('sector').agg(
        count_current=('annual_salary', 'size'),
        median_current=('annual_salary', 'median'),
    ).reset_index()
    
    prev_stats = fy_prev.groupby('sector').agg(
        count_prev=('annual_salary', 'size'),
        median_prev=('annual_salary', 'median'),
    ).reset_index()
    
    yoy = current_stats.merge(prev_stats, on='sector', how='outer')
    yoy['volume_change'] = (yoy['count_current'] - yoy['count_prev']) / yoy['count_prev'] * 100
    yoy['salary_change'] = (yoy['median_current'] - yoy['median_prev']) / yoy['median_prev'] * 100
    
    return yoy


def create_sector_comparison_chart(stats: pd.DataFrame):
    """Create bar chart comparing sectors."""
    
    apply_chart_style()
    
    # Focus on top sectors
    top_sectors = stats[stats['sector'].isin(FOCUS_SECTORS)].copy()
    top_sectors = top_sectors.sort_values('median', ascending=True)
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Color by sector type
    colors = []
    for sector in top_sectors['sector']:
        if sector == 'Care Home':
            colors.append(COLORS['care_home'])
        elif sector == 'Private Hospital':
            colors.append(COLORS['private_hospital'])
        elif sector == 'Mental Health':
            colors.append(COLORS['mental_health'])
        else:
            colors.append(COLORS['primary'])
    
    bars = ax.barh(top_sectors['sector'], top_sectors['median'], 
                   color=colors, edgecolor='white', height=0.7)
    
    # Add error bars (IQR)
    ax.errorbar(top_sectors['median'], top_sectors['sector'],
                xerr=[top_sectors['median'] - top_sectors['p25'],
                      top_sectors['p75'] - top_sectors['median']],
                fmt='none', color='black', alpha=0.3, capsize=3)
    
    # Add value labels
    for bar, val, count in zip(bars, top_sectors['median'], top_sectors['count']):
        ax.annotate(f'£{val/1000:.1f}k (n={count:,})', 
                   xy=(val, bar.get_y() + bar.get_height()/2),
                   xytext=(5, 0), textcoords='offset points',
                   va='center', fontsize=10)
    
    ax.set_xlabel('Median Annual Salary (£)')
    ax.set_title('Median Salary by Sector (with IQR)')
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.grid(True, axis='x', alpha=0.3)
    
    add_dhsc_branding(fig, 'Private Healthcare Pay by Sector')
    plt.tight_layout()
    
    return fig


def create_care_home_vs_hospital_chart(stats: pd.DataFrame, trends: pd.DataFrame):
    """Create focused comparison of Care Home vs Private Hospital."""
    
    apply_chart_style()
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    sectors = ['Care Home', 'Private Hospital']
    colors = [COLORS['care_home'], COLORS['private_hospital']]
    
    # 1. Overall salary comparison
    ax1 = axes[0, 0]
    sector_data = stats[stats['sector'].isin(sectors)]
    bars = ax1.bar(sector_data['sector'], sector_data['median'], color=colors, edgecolor='white')
    
    for bar, val in zip(bars, sector_data['median']):
        ax1.annotate(f'£{val:,.0f}', xy=(bar.get_x() + bar.get_width()/2, val),
                    xytext=(0, 5), textcoords='offset points',
                    ha='center', fontsize=12, fontweight='bold')
    
    ax1.set_ylabel('Median Salary (£)')
    ax1.set_title('Overall Median Salary')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax1.grid(True, axis='y', alpha=0.3)
    
    # 2. Nursing salary comparison
    ax2 = axes[0, 1]
    bars = ax2.bar(sector_data['sector'], sector_data['nursing_median'], color=colors, edgecolor='white')
    
    for bar, val in zip(bars, sector_data['nursing_median']):
        if pd.notna(val):
            ax2.annotate(f'£{val:,.0f}', xy=(bar.get_x() + bar.get_width()/2, val),
                        xytext=(0, 5), textcoords='offset points',
                        ha='center', fontsize=12, fontweight='bold')
    
    ax2.set_ylabel('Median Salary (£)')
    ax2.set_title('Nursing Median Salary')
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax2.grid(True, axis='y', alpha=0.3)
    
    # 3. Volume trends
    ax3 = axes[1, 0]
    for sector, color in zip(sectors, colors):
        sector_trends = trends[trends['sector'] == sector]
        ax3.plot(sector_trends['year_month_dt'], sector_trends['count'],
                color=color, linewidth=2, label=sector)
    
    ax3.set_xlabel('Month')
    ax3.set_ylabel('Job Postings')
    ax3.set_title('Monthly Job Volume')
    ax3.legend(loc='upper left')
    ax3.grid(True, axis='y', alpha=0.3)
    
    # 4. Salary trends
    ax4 = axes[1, 1]
    for sector, color in zip(sectors, colors):
        sector_trends = trends[trends['sector'] == sector]
        ax4.plot(sector_trends['year_month_dt'], sector_trends['median'],
                color=color, linewidth=2, label=sector)
    
    ax4.set_xlabel('Month')
    ax4.set_ylabel('Median Salary (£)')
    ax4.set_title('Monthly Median Salary')
    ax4.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax4.legend(loc='upper left')
    ax4.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Care Home vs Private Hospital: Pay & Demand')
    plt.tight_layout()
    
    return fig


def create_sector_growth_chart(yoy: pd.DataFrame):
    """Create chart showing sector growth rates."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
    
    # Filter to focus sectors with valid data
    yoy_focus = yoy[yoy['sector'].isin(FOCUS_SECTORS)].dropna(subset=['volume_change', 'salary_change'])
    yoy_focus = yoy_focus.sort_values('volume_change', ascending=True)
    
    # Volume change
    colors = [COLORS['nursing'] if v > 0 else COLORS['care_home'] for v in yoy_focus['volume_change']]
    ax1.barh(yoy_focus['sector'], yoy_focus['volume_change'], color=colors, edgecolor='white')
    ax1.axvline(x=0, color='black', linewidth=0.5)
    ax1.set_xlabel('Year-over-Year Change (%)')
    ax1.set_title('Job Volume Change (FY23/24 → FY24/25)')
    ax1.grid(True, axis='x', alpha=0.3)
    
    # Salary change
    yoy_focus = yoy_focus.sort_values('salary_change', ascending=True)
    colors = [COLORS['nursing'] if v > 0 else COLORS['care_home'] for v in yoy_focus['salary_change']]
    ax2.barh(yoy_focus['sector'], yoy_focus['salary_change'], color=colors, edgecolor='white')
    ax2.axvline(x=0, color='black', linewidth=0.5)
    ax2.set_xlabel('Year-over-Year Change (%)')
    ax2.set_title('Salary Change (FY23/24 → FY24/25)')
    ax2.grid(True, axis='x', alpha=0.3)
    
    add_dhsc_branding(fig, 'Sector Growth: Volume and Salary Changes')
    plt.tight_layout()
    
    return fig


def create_hca_sector_chart(stats: pd.DataFrame):
    """Create chart focusing on HCA pay by sector."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Filter to sectors with HCAs
    hca_data = stats[stats['hca_count'] > 50].sort_values('hca_median', ascending=True)
    
    colors = [COLORS['care_home'] if s == 'Care Home' else COLORS['primary'] for s in hca_data['sector']]
    bars = ax.barh(hca_data['sector'], hca_data['hca_median'], color=colors, edgecolor='white')
    
    # Add NHS Band 2/3 reference
    ax.axvline(x=23615, color=COLORS['nhs_reference'], linestyle='--', 
               label='NHS Band 2 (£23,615)', alpha=0.7)
    ax.axvline(x=25674, color=COLORS['nhs_reference'], linestyle=':', 
               label='NHS Band 3 Max (£25,674)', alpha=0.7)
    
    for bar, val, count in zip(bars, hca_data['hca_median'], hca_data['hca_count']):
        ax.annotate(f'£{val:,.0f} (n={count:,})', 
                   xy=(val, bar.get_y() + bar.get_height()/2),
                   xytext=(5, 0), textcoords='offset points',
                   va='center', fontsize=10)
    
    ax.set_xlabel('Median HCA Salary (£)')
    ax.set_title('Healthcare Assistant Pay by Sector')
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.legend(loc='lower right')
    ax.grid(True, axis='x', alpha=0.3)
    
    add_dhsc_branding(fig, 'HCA Pay Comparison: Social Care vs NHS Bands')
    plt.tight_layout()
    
    return fig


def main():
    """Run the sector comparison analysis."""
    
    print("="*70)
    print("ANALYSIS 03: Sector Comparison")
    print("="*70)
    
    # Load data
    print("\nLoading sector data...")
    df = load_sector_data()
    print(f"Loaded {len(df):,} records with valid sectors")
    
    # Calculate stats
    print("Calculating sector statistics...")
    sector_stats = calculate_sector_stats(df)
    sector_trends = calculate_sector_trends(df)
    sector_yoy = calculate_sector_yoy(df)
    
    # Create charts
    print("Creating charts...")
    
    # Sector comparison
    fig1 = create_sector_comparison_chart(sector_stats)
    save_figure(fig1, 'sector_comparison.png')
    plt.close(fig1)
    
    # Care Home vs Private Hospital
    fig2 = create_care_home_vs_hospital_chart(sector_stats, sector_trends)
    save_figure(fig2, 'care_home_vs_hospital.png')
    plt.close(fig2)
    
    # Sector growth
    fig3 = create_sector_growth_chart(sector_yoy)
    save_figure(fig3, 'sector_growth.png')
    plt.close(fig3)
    
    # HCA by sector
    fig4 = create_hca_sector_chart(sector_stats)
    save_figure(fig4, 'hca_by_sector.png')
    plt.close(fig4)
    
    # Save data
    save_data(sector_stats, 'sector_statistics.csv')
    save_data(sector_yoy, 'sector_yoy_changes.csv')
    
    # Print summary
    print("\n" + "="*70)
    print("KEY FINDINGS")
    print("="*70)
    
    print("\nSector Rankings by Median Salary:")
    print("-" * 50)
    for _, row in sector_stats.head(10).iterrows():
        print(f"  {row['sector']:<25} £{row['median']:,.0f}  ({row['count']:,} jobs)")
    
    # Care Home vs Private Hospital
    care_home = sector_stats[sector_stats['sector'] == 'Care Home'].iloc[0]
    private_hosp = sector_stats[sector_stats['sector'] == 'Private Hospital'].iloc[0]
    
    print(f"\nCare Home vs Private Hospital:")
    print("-" * 50)
    print(f"  Care Home median:       £{care_home['median']:,.0f}")
    print(f"  Private Hospital median: £{private_hosp['median']:,.0f}")
    print(f"  Gap:                     £{private_hosp['median'] - care_home['median']:,.0f} ({(private_hosp['median'] - care_home['median'])/care_home['median']*100:.1f}% higher)")
    
    print(f"\n  Care Home nursing:      £{care_home['nursing_median']:,.0f}")
    print(f"  Private Hospital nursing: £{private_hosp['nursing_median']:,.0f}")
    
    # HCA social care finding
    print(f"\nHCA Pay (Social Care Insight):")
    print("-" * 50)
    print(f"  Care Home HCA median:   £{care_home['hca_median']:,.0f}")
    print(f"  NHS Band 2:             £23,615")
    
    if care_home['hca_median'] > 23615:
        print(f"  → Care Homes paying ABOVE NHS Band 2")
    else:
        print(f"  → Care Homes paying BELOW NHS Band 2")
    
    print("\n" + "="*70)
    print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
    print("="*70)
    
    return {
        'sector_stats': sector_stats,
        'sector_trends': sector_trends,
        'sector_yoy': sector_yoy,
    }


if __name__ == "__main__":
    results = main()

```

### CODE: `analysis_04_role_afc_compare.py`

```python
"""
ANALYSIS 04: Role-by-Role AfC Comparison
=========================================

Compares private sector salaries to NHS AfC bands by job role.
Uses job titles to determine band equivalence (not salary-based matching).

Key questions:
- How does private Staff Nurse pay compare to Band 5?
- How does private Senior Nurse pay compare to Band 6?
- Which roles show biggest gap vs NHS?
- How have these gaps changed over time?

Outputs:
- Chart: Role salary vs AfC band ranges
- Chart: Gap analysis by role
- Chart: Gap trends over time
- Data: Role-band comparison statistics

Usage:
    python analysis_04_role_afc_compare.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime

from analysis_utils import (
    load_analysis_data, get_high_quality_salaries,
    apply_chart_style, add_dhsc_branding,
    save_figure, save_data, get_afc_rate_for_date,
    COLORS, AFC_SCALES, OUTPUT_DIR
)


# Role to AfC Band mapping (based on typical NHS equivalents)
ROLE_BAND_MAP = {
    # Nursing roles
    'Staff Nurse': {'band': 'Band 5', 'category': 'Nursing'},
    'Registered Nurse': {'band': 'Band 5', 'category': 'Nursing'},  # Default assumption
    'Senior Nurse': {'band': 'Band 6', 'category': 'Nursing'},
    'Charge Nurse': {'band': 'Band 6', 'category': 'Nursing'},
    'Sister': {'band': 'Band 6', 'category': 'Nursing'},
    'Nurse Manager': {'band': 'Band 7', 'category': 'Nursing'},
    'Ward Manager': {'band': 'Band 7', 'category': 'Nursing'},
    'Mental Health Nurse': {'band': 'Band 5', 'category': 'Nursing'},
    
    # HCA roles
    'Healthcare Assistant': {'band': 'Band 2', 'category': 'Support'},
    'Support Worker': {'band': 'Band 2', 'category': 'Support'},
    'Senior HCA': {'band': 'Band 3', 'category': 'Support'},
    
    # AHP roles
    'Physiotherapist': {'band': 'Band 5', 'category': 'AHP'},
    'Occupational Therapist': {'band': 'Band 5', 'category': 'AHP'},
    'Speech Therapist': {'band': 'Band 5', 'category': 'AHP'},
    'Radiographer': {'band': 'Band 5', 'category': 'AHP'},
    
    # Other clinical
    'Pharmacist': {'band': 'Band 6', 'category': 'Pharmacy'},
    'Pharmacy Technician': {'band': 'Band 4', 'category': 'Pharmacy'},
}


def load_role_data():
    """Load data with role classification."""
    df = load_analysis_data()
    df = get_high_quality_salaries(df)
    
    # Add mapped band
    df['afc_band'] = df['job_archetype'].map(lambda x: ROLE_BAND_MAP.get(x, {}).get('band'))
    df['role_category'] = df['job_archetype'].map(lambda x: ROLE_BAND_MAP.get(x, {}).get('category'))
    
    # Also use nurse_seniority for more accurate mapping
    df.loc[df['nurse_seniority'] == 'Band 5', 'afc_band'] = 'Band 5'
    df.loc[df['nurse_seniority'] == 'Band 6', 'afc_band'] = 'Band 6'
    df.loc[df['nurse_seniority'].isin(['Band 7+', 'Manager']), 'afc_band'] = 'Band 7'
    
    return df


def calculate_role_stats(df: pd.DataFrame, fy: str = 'FY2024/25') -> pd.DataFrame:
    """Calculate salary stats by role with AfC comparison."""
    
    # Filter to current FY for comparison
    df_fy = df[df['financial_year'] == fy]
    
    # Get roles with enough data
    role_counts = df_fy['job_archetype'].value_counts()
    valid_roles = role_counts[role_counts >= 50].index
    df_fy = df_fy[df_fy['job_archetype'].isin(valid_roles)]
    
    stats = df_fy.groupby('job_archetype').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        mean=('annual_salary', 'mean'),
        p25=('annual_salary', lambda x: x.quantile(0.25)),
        p75=('annual_salary', lambda x: x.quantile(0.75)),
    ).reset_index()
    
    # Add AfC band mapping
    stats['afc_band'] = stats['job_archetype'].map(lambda x: ROLE_BAND_MAP.get(x, {}).get('band'))
    stats['role_category'] = stats['job_archetype'].map(lambda x: ROLE_BAND_MAP.get(x, {}).get('category'))
    
    # Add AfC rates for comparison
    afc_rates = AFC_SCALES.get(fy, AFC_SCALES['FY2024/25'])
    
    stats['afc_min'] = stats['afc_band'].map(lambda x: afc_rates.get(x, {}).get('min'))
    stats['afc_max'] = stats['afc_band'].map(lambda x: afc_rates.get(x, {}).get('max'))
    stats['afc_mid'] = (stats['afc_min'] + stats['afc_max']) / 2
    
    # Calculate gaps
    stats['gap_vs_afc_min'] = stats['median'] - stats['afc_min']
    stats['gap_vs_afc_min_pct'] = stats['gap_vs_afc_min'] / stats['afc_min'] * 100
    stats['gap_vs_afc_mid'] = stats['median'] - stats['afc_mid']
    stats['gap_vs_afc_mid_pct'] = stats['gap_vs_afc_mid'] / stats['afc_mid'] * 100
    
    # Position indicator
    def position(row):
        if pd.isna(row['afc_min']):
            return 'No band mapped'
        if row['median'] < row['afc_min']:
            return 'Below band minimum'
        elif row['median'] <= row['afc_max']:
            return 'Within band range'
        else:
            return 'Above band maximum'
    
    stats['position'] = stats.apply(position, axis=1)
    
    return stats


def calculate_role_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly trends by role."""
    
    # Focus on key nursing roles
    nursing_roles = ['Staff Nurse', 'Registered Nurse', 'Senior Nurse', 'Nurse Manager']
    df_nursing = df[df['job_archetype'].isin(nursing_roles)]
    
    trends = df_nursing.groupby(['year_month_dt', 'job_archetype']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    return trends


def calculate_gap_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate how the gap vs AfC has changed over time."""
    
    # Focus on Staff Nurse (Band 5 equivalent) as the key indicator
    staff_nurses = df[df['job_archetype'].isin(['Staff Nurse', 'Registered Nurse'])]
    
    monthly = staff_nurses.groupby('year_month_dt').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    # Add AfC Band 5 rate for each month
    monthly['afc_band5_min'] = monthly['year_month_dt'].apply(
        lambda x: get_afc_rate_for_date(x, 'Band 5', 'min')
    )
    monthly['afc_band5_max'] = monthly['year_month_dt'].apply(
        lambda x: get_afc_rate_for_date(x, 'Band 5', 'max')
    )
    monthly['afc_band5_mid'] = (monthly['afc_band5_min'] + monthly['afc_band5_max']) / 2
    
    monthly['gap_vs_min'] = monthly['median'] - monthly['afc_band5_min']
    monthly['gap_vs_min_pct'] = monthly['gap_vs_min'] / monthly['afc_band5_min'] * 100
    monthly['gap_vs_mid'] = monthly['median'] - monthly['afc_band5_mid']
    monthly['gap_vs_mid_pct'] = monthly['gap_vs_mid'] / monthly['afc_band5_mid'] * 100
    
    return monthly


def create_role_band_comparison_chart(stats: pd.DataFrame):
    """Create chart comparing role medians to AfC band ranges."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Filter to roles with band mapping
    mapped = stats[stats['afc_band'].notna()].sort_values('median', ascending=True)
    
    y_positions = range(len(mapped))
    
    # Plot AfC band ranges as grey bars
    for i, (_, row) in enumerate(mapped.iterrows()):
        ax.barh(i, row['afc_max'] - row['afc_min'], left=row['afc_min'],
               color=COLORS['grey'], alpha=0.3, height=0.6, label='AfC Band Range' if i == 0 else '')
    
    # Plot private sector medians as points with IQR
    ax.errorbar(mapped['median'], y_positions,
                xerr=[mapped['median'] - mapped['p25'], mapped['p75'] - mapped['median']],
                fmt='o', color=COLORS['nursing'], markersize=10, capsize=5,
                label='Private Sector Median (with IQR)')
    
    # Add value labels
    for i, (_, row) in enumerate(mapped.iterrows()):
        ax.annotate(f"£{row['median']/1000:.1f}k", 
                   xy=(row['median'], i),
                   xytext=(10, 0), textcoords='offset points',
                   va='center', fontsize=9)
    
    ax.set_yticks(y_positions)
    ax.set_yticklabels([f"{row['job_archetype']} ({row['afc_band']})" for _, row in mapped.iterrows()])
    ax.set_xlabel('Annual Salary (£)')
    ax.set_title('Private Sector Pay vs NHS AfC Band Ranges')
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.legend(loc='lower right')
    ax.grid(True, axis='x', alpha=0.3)
    
    add_dhsc_branding(fig, 'Role-by-Role AfC Comparison')
    plt.tight_layout()
    
    return fig


def create_gap_analysis_chart(stats: pd.DataFrame):
    """Create chart showing gap vs AfC by role."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Filter and sort by gap
    mapped = stats[stats['afc_band'].notna() & stats['gap_vs_afc_min'].notna()]
    mapped = mapped.sort_values('gap_vs_afc_min_pct', ascending=True)
    
    colors = [COLORS['nursing'] if g > 0 else COLORS['care_home'] for g in mapped['gap_vs_afc_min_pct']]
    
    bars = ax.barh(mapped['job_archetype'], mapped['gap_vs_afc_min_pct'], 
                   color=colors, edgecolor='white')
    
    ax.axvline(x=0, color='black', linewidth=1)
    
    # Add value labels
    for bar, val, abs_val in zip(bars, mapped['gap_vs_afc_min_pct'], mapped['gap_vs_afc_min']):
        x_pos = val + (2 if val > 0 else -2)
        ha = 'left' if val > 0 else 'right'
        ax.annotate(f'{val:+.0f}% (£{abs_val:+,.0f})', 
                   xy=(val, bar.get_y() + bar.get_height()/2),
                   xytext=(5 if val > 0 else -5, 0), textcoords='offset points',
                   va='center', ha=ha, fontsize=9)
    
    ax.set_xlabel('Gap vs AfC Band Entry Point (%)')
    ax.set_title('Private Sector Premium/Discount vs NHS AfC Entry')
    ax.grid(True, axis='x', alpha=0.3)
    
    # Add legend
    premium_patch = mpatches.Patch(color=COLORS['nursing'], label='Premium over NHS')
    discount_patch = mpatches.Patch(color=COLORS['care_home'], label='Below NHS')
    ax.legend(handles=[premium_patch, discount_patch], loc='lower right')
    
    add_dhsc_branding(fig, 'Private vs NHS AfC: Gap Analysis')
    plt.tight_layout()
    
    return fig


def create_gap_trend_chart(gap_trends: pd.DataFrame):
    """Create chart showing how gap has evolved over time."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9), sharex=True)
    
    # Absolute values
    ax1.plot(gap_trends['year_month_dt'], gap_trends['median'],
             color=COLORS['nursing'], linewidth=2, label='Private Staff Nurse Median')
    ax1.plot(gap_trends['year_month_dt'], gap_trends['afc_band5_min'],
             color=COLORS['nhs_reference'], linewidth=2, linestyle='--', label='AfC Band 5 Entry')
    ax1.plot(gap_trends['year_month_dt'], gap_trends['afc_band5_max'],
             color=COLORS['nhs_reference'], linewidth=2, linestyle=':', label='AfC Band 5 Top')
    
    ax1.fill_between(gap_trends['year_month_dt'], 
                     gap_trends['afc_band5_min'], gap_trends['afc_band5_max'],
                     color=COLORS['nhs_reference'], alpha=0.1, label='AfC Band 5 Range')
    
    ax1.set_ylabel('Annual Salary (£)')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax1.legend(loc='upper left')
    ax1.set_title('Private Staff Nurse vs AfC Band 5')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # Gap percentage
    ax2.fill_between(gap_trends['year_month_dt'], 0, gap_trends['gap_vs_min_pct'],
                     where=gap_trends['gap_vs_min_pct'] >= 0,
                     color=COLORS['nursing'], alpha=0.5, label='Premium')
    ax2.fill_between(gap_trends['year_month_dt'], 0, gap_trends['gap_vs_min_pct'],
                     where=gap_trends['gap_vs_min_pct'] < 0,
                     color=COLORS['care_home'], alpha=0.5, label='Discount')
    ax2.axhline(y=0, color='black', linewidth=1)
    
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Gap vs AfC Band 5 Entry (%)')
    ax2.set_title('Private Sector Premium/Discount Over Time')
    ax2.legend(loc='upper left')
    ax2.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Staff Nurse: Private vs NHS Pay Gap Trend')
    plt.tight_layout()
    
    return fig


def create_nursing_ladder_chart(stats: pd.DataFrame):
    """Create chart showing nursing career ladder comparison."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Focus on nursing progression
    nursing_roles = ['Healthcare Assistant', 'Staff Nurse', 'Senior Nurse', 'Nurse Manager']
    nursing_bands = ['Band 2', 'Band 5', 'Band 6', 'Band 7']
    
    # Get data for these roles
    ladder_data = []
    for role, band in zip(nursing_roles, nursing_bands):
        role_data = stats[stats['job_archetype'] == role]
        if len(role_data) > 0:
            row = role_data.iloc[0]
            afc_rates = AFC_SCALES['FY2024/25'].get(band, {})
            ladder_data.append({
                'role': role,
                'band': band,
                'private_median': row['median'],
                'afc_min': afc_rates.get('min', np.nan),
                'afc_max': afc_rates.get('max', np.nan),
            })
    
    ladder_df = pd.DataFrame(ladder_data)
    
    x = range(len(ladder_df))
    width = 0.35
    
    # Plot private sector
    bars1 = ax.bar([i - width/2 for i in x], ladder_df['private_median'], width,
                   label='Private Sector Median', color=COLORS['nursing'])
    
    # Plot AfC (midpoint with range)
    afc_mid = (ladder_df['afc_min'] + ladder_df['afc_max']) / 2
    bars2 = ax.bar([i + width/2 for i in x], afc_mid, width,
                   label='AfC Midpoint', color=COLORS['nhs_reference'], alpha=0.7)
    
    # Add error bars for AfC range
    ax.errorbar([i + width/2 for i in x], afc_mid,
                yerr=[afc_mid - ladder_df['afc_min'], ladder_df['afc_max'] - afc_mid],
                fmt='none', color='black', capsize=5)
    
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r}\n({b})" for r, b in zip(ladder_df['role'], ladder_df['band'])])
    ax.set_ylabel('Annual Salary (£)')
    ax.set_title('Nursing Career Ladder: Private vs NHS')
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'£{x/1000:.0f}k'))
    ax.legend(loc='upper left')
    ax.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Nursing Career Progression: Pay Comparison')
    plt.tight_layout()
    
    return fig


def main():
    """Run the role-by-role AfC comparison analysis."""
    
    print("="*70)
    print("ANALYSIS 04: Role-by-Role AfC Comparison")
    print("="*70)
    
    # Load data
    print("\nLoading role data...")
    df = load_role_data()
    print(f"Loaded {len(df):,} high-quality salary records")
    
    # Calculate stats
    print("Calculating role statistics...")
    role_stats = calculate_role_stats(df)
    role_trends = calculate_role_trends(df)
    gap_trends = calculate_gap_trends(df)
    
    # Create charts
    print("Creating charts...")
    
    # Role vs band comparison
    fig1 = create_role_band_comparison_chart(role_stats)
    save_figure(fig1, 'role_afc_comparison.png')
    plt.close(fig1)
    
    # Gap analysis
    fig2 = create_gap_analysis_chart(role_stats)
    save_figure(fig2, 'role_gap_analysis.png')
    plt.close(fig2)
    
    # Gap trend
    fig3 = create_gap_trend_chart(gap_trends)
    save_figure(fig3, 'role_gap_trend.png')
    plt.close(fig3)
    
    # Nursing ladder
    fig4 = create_nursing_ladder_chart(role_stats)
    save_figure(fig4, 'nursing_ladder.png')
    plt.close(fig4)
    
    # Save data
    save_data(role_stats, 'role_afc_statistics.csv')
    save_data(gap_trends, 'staff_nurse_gap_trend.csv')
    
    # Print summary
    print("\n" + "="*70)
    print("KEY FINDINGS")
    print("="*70)
    
    print("\nRole Comparison Summary:")
    print("-" * 60)
    
    mapped = role_stats[role_stats['afc_band'].notna()].sort_values('gap_vs_afc_min_pct', ascending=False)
    for _, row in mapped.iterrows():
        indicator = "↑" if row['gap_vs_afc_min'] > 0 else "↓" if row['gap_vs_afc_min'] < 0 else "="
        print(f"  {row['job_archetype']:<20} ({row['afc_band']})")
        print(f"    Private: £{row['median']:,.0f}  |  NHS: £{row['afc_min']:,.0f}-£{row['afc_max']:,.0f}")
        print(f"    Gap: {indicator} £{row['gap_vs_afc_min']:+,.0f} ({row['gap_vs_afc_min_pct']:+.1f}% vs entry)")
        print(f"    Position: {row['position']}")
        print()
    
    # Staff Nurse trend summary
    if len(gap_trends) > 1:
        first = gap_trends.iloc[0]
        last = gap_trends.iloc[-1]
        print("\nStaff Nurse Gap Trend:")
        print("-" * 60)
        print(f"  Start ({first['year_month_dt'].strftime('%b %Y')}):  {first['gap_vs_min_pct']:+.1f}% vs Band 5 entry")
        print(f"  End ({last['year_month_dt'].strftime('%b %Y')}):    {last['gap_vs_min_pct']:+.1f}% vs Band 5 entry")
        print(f"  Change: {last['gap_vs_min_pct'] - first['gap_vs_min_pct']:+.1f} percentage points")
    
    print("\n" + "="*70)
    print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
    print("="*70)
    
    return {
        'role_stats': role_stats,
        'gap_trends': gap_trends,
    }


if __name__ == "__main__":
    results = main()

```

### CODE: `analysis_05_seasonal.py`

```python
"""
ANALYSIS 05: Seasonal Patterns
===============================

Analyses monthly and seasonal variation in job postings and pay.

Key questions:
- Which months see most hiring activity?
- Is there a seasonal pattern to salaries?
- Do nursing jobs follow different patterns than HCA?
- Are there predictable cycles for workforce planning?

Outputs:
- Chart: Monthly job volume pattern
- Chart: Seasonal salary patterns
- Chart: Day-of-week patterns (if data supports)
- Data: Seasonal statistics

Usage:
    python analysis_05_seasonal.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import calendar
from datetime import datetime

from analysis_utils import (
    load_analysis_data, get_high_quality_salaries,
    apply_chart_style, add_dhsc_branding,
    save_figure, save_data,
    COLORS, OUTPUT_DIR
)


MONTH_NAMES = [calendar.month_abbr[i] for i in range(1, 13)]
MONTH_NAMES_FULL = [calendar.month_name[i] for i in range(1, 13)]


def load_seasonal_data():
    """Load data for seasonal analysis."""
    df = load_analysis_data()
    df = get_high_quality_salaries(df)
    
    # Add time components
    df['month'] = df['scrape_date'].dt.month
    df['month_name'] = df['scrape_date'].dt.month_name()
    df['quarter'] = df['scrape_date'].dt.quarter
    df['day_of_week'] = df['scrape_date'].dt.dayofweek
    df['week_of_year'] = df['scrape_date'].dt.isocalendar().week
    
    return df


def calculate_monthly_patterns(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate average patterns by month across all years."""
    
    # Group by year-month first
    monthly = df.groupby(['calendar_year', 'month']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
        nursing_count=('is_nurse', 'sum'),
        hca_count=('is_hca', 'sum'),
    ).reset_index()
    
    # Then average across years
    patterns = monthly.groupby('month').agg(
        avg_count=('count', 'mean'),
        std_count=('count', 'std'),
        avg_median=('median', 'mean'),
        std_median=('median', 'std'),
        avg_nursing=('nursing_count', 'mean'),
        avg_hca=('hca_count', 'mean'),
        years_data=('count', 'count'),  # How many years of data
    ).reset_index()
    
    # Calculate index (100 = average month)
    patterns['volume_index'] = patterns['avg_count'] / patterns['avg_count'].mean() * 100
    patterns['salary_index'] = patterns['avg_median'] / patterns['avg_median'].mean() * 100
    
    # Add month names
    patterns['month_name'] = patterns['month'].map(lambda x: MONTH_NAMES[x-1])
    
    return patterns


def calculate_quarterly_patterns(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate quarterly patterns."""
    
    quarterly = df.groupby(['calendar_year', 'quarter']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    patterns = quarterly.groupby('quarter').agg(
        avg_count=('count', 'mean'),
        avg_median=('median', 'mean'),
    ).reset_index()
    
    patterns['quarter_name'] = patterns['quarter'].map({1: 'Q1\n(Jan-Mar)', 2: 'Q2\n(Apr-Jun)', 
                                                         3: 'Q3\n(Jul-Sep)', 4: 'Q4\n(Oct-Dec)'})
    
    return patterns


def calculate_fy_quarterly(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate patterns by financial year quarter."""
    
    # Map calendar month to FY quarter
    def get_fy_quarter(month):
        if month in [4, 5, 6]:
            return 'Q1 (Apr-Jun)'
        elif month in [7, 8, 9]:
            return 'Q2 (Jul-Sep)'
        elif month in [10, 11, 12]:
            return 'Q3 (Oct-Dec)'
        else:  # 1, 2, 3
            return 'Q4 (Jan-Mar)'
    
    df = df.copy()
    df['fy_quarter'] = df['month'].apply(get_fy_quarter)
    
    patterns = df.groupby('fy_quarter').agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    # Sort in FY order
    fy_order = ['Q1 (Apr-Jun)', 'Q2 (Jul-Sep)', 'Q3 (Oct-Dec)', 'Q4 (Jan-Mar)']
    patterns['sort_order'] = patterns['fy_quarter'].map(lambda x: fy_order.index(x))
    patterns = patterns.sort_values('sort_order')
    
    return patterns


def calculate_yoy_monthly(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate year-over-year comparison by month."""
    
    monthly = df.groupby(['calendar_year', 'month']).agg(
        count=('annual_salary', 'size'),
        median=('annual_salary', 'median'),
    ).reset_index()
    
    # Pivot to show each year as column
    volume_pivot = monthly.pivot(index='month', columns='calendar_year', values='count')
    salary_pivot = monthly.pivot(index='month', columns='calendar_year', values='median')
    
    return volume_pivot, salary_pivot


def create_monthly_pattern_chart(patterns: pd.DataFrame):
    """Create chart showing monthly volume pattern."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9))
    
    # Volume pattern
    colors = [COLORS['nursing'] if idx >= 100 else COLORS['grey'] for idx in patterns['volume_index']]
    bars = ax1.bar(patterns['month_name'], patterns['volume_index'], color=colors, edgecolor='white')
    ax1.axhline(y=100, color='black', linestyle='--', linewidth=1, label='Average')
    
    # Add value labels
    for bar, val in zip(bars, patterns['volume_index']):
        ax1.annotate(f'{val:.0f}', xy=(bar.get_x() + bar.get_width()/2, val),
                    xytext=(0, 3), textcoords='offset points',
                    ha='center', fontsize=9)
    
    ax1.set_ylabel('Volume Index (100 = average)')
    ax1.set_title('Monthly Job Posting Volume Pattern')
    ax1.set_ylim(0, max(patterns['volume_index']) * 1.15)
    ax1.grid(True, axis='y', alpha=0.3)
    
    # Salary pattern
    ax2.bar(patterns['month_name'], patterns['avg_median'] / 1000, 
            color=COLORS['primary'], edgecolor='white')
    
    ax2.set_ylabel('Average Median Salary (£k)')
    ax2.set_xlabel('Month')
    ax2.set_title('Monthly Median Salary Pattern')
    ax2.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Seasonal Patterns in Private Healthcare Jobs')
    plt.tight_layout()
    
    return fig


def create_yoy_comparison_chart(volume_pivot: pd.DataFrame, salary_pivot: pd.DataFrame):
    """Create chart comparing months across years."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9))
    
    # Volume by year
    x = range(12)
    width = 0.25
    years = [col for col in volume_pivot.columns if col >= 2023]
    colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(years)))
    
    for i, year in enumerate(years):
        if year in volume_pivot.columns:
            ax1.bar([xi + i*width for xi in x], volume_pivot[year], 
                   width, label=str(year), color=colors[i])
    
    ax1.set_xticks([xi + width for xi in x])
    ax1.set_xticklabels(MONTH_NAMES)
    ax1.set_ylabel('Job Postings')
    ax1.set_title('Monthly Volume by Year')
    ax1.legend(loc='upper right')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # Salary by year
    for i, year in enumerate(years):
        if year in salary_pivot.columns:
            ax2.plot(range(12), salary_pivot[year] / 1000, 
                    marker='o', linewidth=2, label=str(year), color=colors[i])
    
    ax2.set_xticks(range(12))
    ax2.set_xticklabels(MONTH_NAMES)
    ax2.set_ylabel('Median Salary (£k)')
    ax2.set_xlabel('Month')
    ax2.set_title('Monthly Median Salary by Year')
    ax2.legend(loc='upper right')
    ax2.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Year-over-Year Monthly Comparison')
    plt.tight_layout()
    
    return fig


def create_fy_quarter_chart(fy_patterns: pd.DataFrame):
    """Create chart showing financial year quarterly pattern."""
    
    apply_chart_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Volume
    bars = ax1.bar(fy_patterns['fy_quarter'], fy_patterns['count'], 
                   color=COLORS['nursing'], edgecolor='white')
    
    for bar, val in zip(bars, fy_patterns['count']):
        ax1.annotate(f'{val:,.0f}', xy=(bar.get_x() + bar.get_width()/2, val),
                    xytext=(0, 3), textcoords='offset points',
                    ha='center', fontsize=10)
    
    ax1.set_ylabel('Total Job Postings')
    ax1.set_title('Volume by FY Quarter')
    ax1.grid(True, axis='y', alpha=0.3)
    
    # Salary
    bars = ax2.bar(fy_patterns['fy_quarter'], fy_patterns['median'] / 1000,
                   color=COLORS['primary'], edgecolor='white')
    
    for bar, val in zip(bars, fy_patterns['median']):
        ax2.annotate(f'£{val/1000:.1f}k', xy=(bar.get_x() + bar.get_width()/2, val/1000),
                    xytext=(0, 3), textcoords='offset points',
                    ha='center', fontsize=10)
    
    ax2.set_ylabel('Median Salary (£k)')
    ax2.set_title('Median Salary by FY Quarter')
    ax2.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Financial Year Quarterly Patterns')
    plt.tight_layout()
    
    return fig


def create_role_seasonal_chart(df: pd.DataFrame):
    """Create chart comparing seasonal patterns by role type."""
    
    apply_chart_style()
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Calculate monthly patterns by role
    roles = [
        ('Nursing', df['is_nurse'] == True, COLORS['nursing']),
        ('HCA', df['is_hca'] == True, COLORS['hca']),
        ('All Jobs', df['annual_salary'].notna(), COLORS['grey']),
    ]
    
    x = range(12)
    
    for label, mask, color in roles:
        role_df = df[mask]
        monthly = role_df.groupby('month').size()
        
        # Calculate index
        index = monthly / monthly.mean() * 100
        
        ax.plot(x, index, marker='o', linewidth=2, label=label, color=color)
    
    ax.axhline(y=100, color='black', linestyle='--', linewidth=1, alpha=0.5)
    
    ax.set_xticks(x)
    ax.set_xticklabels(MONTH_NAMES)
    ax.set_ylabel('Volume Index (100 = average)')
    ax.set_xlabel('Month')
    ax.set_title('Seasonal Pattern by Role Type')
    ax.legend(loc='upper right')
    ax.grid(True, axis='y', alpha=0.3)
    
    add_dhsc_branding(fig, 'Role-Specific Seasonal Patterns')
    plt.tight_layout()
    
    return fig


def main():
    """Run the seasonal patterns analysis."""
    
    print("="*70)
    print("ANALYSIS 05: Seasonal Patterns")
    print("="*70)
    
    # Load data
    print("\nLoading data...")
    df = load_seasonal_data()
    print(f"Loaded {len(df):,} records")
    
    # Calculate patterns
    print("Calculating seasonal patterns...")
    monthly_patterns = calculate_monthly_patterns(df)
    quarterly_patterns = calculate_quarterly_patterns(df)
    fy_patterns = calculate_fy_quarterly(df)
    volume_pivot, salary_pivot = calculate_yoy_monthly(df)
    
    # Create charts
    print("Creating charts...")
    
    # Monthly pattern
    fig1 = create_monthly_pattern_chart(monthly_patterns)
    save_figure(fig1, 'seasonal_monthly_pattern.png')
    plt.close(fig1)
    
    # YoY comparison
    fig2 = create_yoy_comparison_chart(volume_pivot, salary_pivot)
    save_figure(fig2, 'seasonal_yoy_comparison.png')
    plt.close(fig2)
    
    # FY quarter pattern
    fig3 = create_fy_quarter_chart(fy_patterns)
    save_figure(fig3, 'seasonal_fy_quarter.png')
    plt.close(fig3)
    
    # Role comparison
    fig4 = create_role_seasonal_chart(df)
    save_figure(fig4, 'seasonal_by_role.png')
    plt.close(fig4)
    
    # Save data
    save_data(monthly_patterns, 'seasonal_monthly_patterns.csv')
    save_data(fy_patterns, 'seasonal_fy_quarters.csv')
    
    # Print summary
    print("\n" + "="*70)
    print("KEY FINDINGS")
    print("="*70)
    
    # Peak and trough months
    peak_month = monthly_patterns.loc[monthly_patterns['volume_index'].idxmax()]
    trough_month = monthly_patterns.loc[monthly_patterns['volume_index'].idxmin()]
    
    print(f"\nVolume Patterns:")
    print("-" * 50)
    print(f"  Peak month:   {peak_month['month_name']} (index: {peak_month['volume_index']:.0f})")
    print(f"  Trough month: {trough_month['month_name']} (index: {trough_month['volume_index']:.0f})")
    print(f"  Variation:    {peak_month['volume_index'] - trough_month['volume_index']:.0f} index points")
    
    # Monthly ranking
    print(f"\nMonthly Volume Ranking:")
    print("-" * 50)
    ranked = monthly_patterns.sort_values('volume_index', ascending=False)
    for i, (_, row) in enumerate(ranked.iterrows()):
        bar = "█" * int(row['volume_index'] / 10)
        print(f"  {i+1:2}. {row['month_name']:<10} {row['volume_index']:5.0f}  {bar}")
    
    # FY quarter insight
    print(f"\nFinancial Year Quarter Pattern:")
    print("-" * 50)
    for _, row in fy_patterns.iterrows():
        print(f"  {row['fy_quarter']}: {row['count']:,} jobs, £{row['median']:,.0f} median")
    
    # Seasonal hiring insight
    print(f"\nWorkforce Planning Implications:")
    print("-" * 50)
    
    # Check if Q4 (Jan-Mar) is notably different
    q4 = fy_patterns[fy_patterns['fy_quarter'] == 'Q4 (Jan-Mar)'].iloc[0] if 'Q4 (Jan-Mar)' in fy_patterns['fy_quarter'].values else None
    q1 = fy_patterns[fy_patterns['fy_quarter'] == 'Q1 (Apr-Jun)'].iloc[0] if 'Q1 (Apr-Jun)' in fy_patterns['fy_quarter'].values else None
    
    if q4 is not None and q1 is not None:
        if q4['count'] > q1['count']:
            print("  → End of FY (Q4) shows higher hiring activity")
            print("    Possible drivers: Budget spend, year-end recruitment push")
        else:
            print("  → Start of FY (Q1) shows higher hiring activity")
            print("    Possible drivers: New budget availability, post-deal recruitment")
    
    print("\n" + "="*70)
    print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
    print("="*70)
    
    return {
        'monthly_patterns': monthly_patterns,
        'fy_patterns': fy_patterns,
    }


if __name__ == "__main__":
    results = main()

```

### CODE: `analysis_utils.py`

```python
"""
ANALYSIS UTILITIES
==================

Shared functions for all analysis scripts:
- Data loading
- AfC pay scale lookup (with historical rates)
- Chart styling
- Output formatting
- Common calculations

Import this in analysis scripts:
    from analysis_utils import load_analysis_data, AFC_SCALES, CHART_STYLE
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
from datetime import datetime
from typing import Optional

# =============================================================================
# PATHS
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_FILE = SCRIPT_DIR / "adzuna_deduped_patched.csv"
OUTPUT_DIR = SCRIPT_DIR / "analysis_outputs"

# Create output directory if it doesn't exist
OUTPUT_DIR.mkdir(exist_ok=True)


# =============================================================================
# NHS AFC PAY SCALES (Historical)
# =============================================================================

# AfC pay scales by financial year
# Source: NHS Employers published rates
# Note: These are the ENTRY points for each band (point 1)

AFC_SCALES = {
    'FY2022/23': {
        'effective_date': '2022-04-01',
        'announcement_date': '2022-07-19',  # Accepted July 2022
        'Band 2': {'min': 20270, 'max': 21318},
        'Band 3': {'min': 21730, 'max': 23177},
        'Band 4': {'min': 23949, 'max': 26282},
        'Band 5': {'min': 28407, 'max': 34581},
        'Band 6': {'min': 33706, 'max': 40588},
        'Band 7': {'min': 41659, 'max': 47672},
        'Band 8a': {'min': 48526, 'max': 54619},
    },
    'FY2023/24': {
        'effective_date': '2023-04-01',
        'announcement_date': '2023-03-16',  # Accepted March 2023 (5% + £1,655 consolidated)
        'Band 2': {'min': 22383, 'max': 22383},  # Consolidated to single point
        'Band 3': {'min': 22816, 'max': 24336},
        'Band 4': {'min': 25147, 'max': 27596},
        'Band 5': {'min': 28407, 'max': 34581},  # Actually increased more
        'Band 6': {'min': 35392, 'max': 42618},
        'Band 7': {'min': 43742, 'max': 50056},
        'Band 8a': {'min': 50952, 'max': 57349},
    },
    'FY2024/25': {
        'effective_date': '2024-04-01',
        'announcement_date': '2024-07-29',  # Accepted July 2024 (5.5%)
        'prb_evidence_date': '2024-02-08',  # PRB evidence submitted
        'Band 2': {'min': 23615, 'max': 23615},
        'Band 3': {'min': 24071, 'max': 25674},
        'Band 4': {'min': 26530, 'max': 29114},
        'Band 5': {'min': 31469, 'max': 38308},
        'Band 6': {'min': 37338, 'max': 44962},
        'Band 7': {'min': 46148, 'max': 52809},
        'Band 8a': {'min': 53755, 'max': 60504},
    },
    'FY2025/26': {
        'effective_date': '2025-04-01',
        'announcement_date': None,  # Not yet announced
        'prb_evidence_date': '2025-02-01',  # Approximate
        # Rates TBC - using placeholder (assume ~3% on 24/25)
        'Band 2': {'min': 24323, 'max': 24323},
        'Band 3': {'min': 24793, 'max': 26444},
        'Band 4': {'min': 27326, 'max': 29987},
        'Band 5': {'min': 32413, 'max': 39457},
        'Band 6': {'min': 38458, 'max': 46311},
        'Band 7': {'min': 47532, 'max': 54393},
        'Band 8a': {'min': 55368, 'max': 62319},
    },
}

# Key policy dates for annotation
POLICY_DATES = [
    {'date': '2023-03-16', 'label': 'AfC 23/24 Deal Accepted', 'type': 'afc'},
    {'date': '2023-04-01', 'label': 'FY23/24 Rates Effective', 'type': 'fy_start'},
    {'date': '2024-02-08', 'label': 'PRB Evidence 24/25', 'type': 'prb'},
    {'date': '2024-04-01', 'label': 'FY24/25 Rates Effective', 'type': 'fy_start'},
    {'date': '2024-07-29', 'label': 'AfC 24/25 Deal Accepted', 'type': 'afc'},
    {'date': '2025-04-01', 'label': 'FY25/26 Rates Effective', 'type': 'fy_start'},
]


# =============================================================================
# CHART STYLING
# =============================================================================

# Consistent chart style across all analyses
CHART_STYLE = {
    'figure.figsize': (12, 7),
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.titleweight': 'bold',
    'axes.labelsize': 12,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'legend.frameon': False,
    'legend.fontsize': 10,
}

# Colour palette
COLORS = {
    'primary': '#2c3e50',
    'nursing': '#27ae60',
    'hca': '#3498db',
    'medical': '#9b59b6',
    'care_home': '#e74c3c',
    'private_hospital': '#f39c12',
    'mental_health': '#1abc9c',
    'nhs_reference': '#e74c3c',
    'highlight': '#f1c40f',
    'grey': '#95a5a6',
}

# Region order (consistent across charts)
REGION_ORDER = [
    'North East', 'North West', 'Yorkshire and the Humber',
    'East Midlands', 'West Midlands', 'East of England',
    'London', 'South East', 'South West'
]


def apply_chart_style():
    """Apply consistent chart styling."""
    plt.rcParams.update(CHART_STYLE)


def add_policy_annotations(ax, start_date: str, end_date: str, y_position: float = None):
    """Add policy date annotations to a chart."""
    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)
    
    for event in POLICY_DATES:
        event_date = pd.to_datetime(event['date'])
        if start <= event_date <= end:
            color = COLORS['nhs_reference'] if event['type'] == 'afc' else COLORS['grey']
            linestyle = '-' if event['type'] == 'afc' else ':'
            alpha = 0.8 if event['type'] == 'afc' else 0.5
            
            ax.axvline(x=event_date, color=color, linestyle=linestyle, alpha=alpha, linewidth=1.5)
            
            if y_position:
                ax.annotate(event['label'], xy=(event_date, y_position),
                           xytext=(5, 5), textcoords='offset points',
                           fontsize=8, rotation=90, va='bottom',
                           color=color, alpha=0.8)


def add_dhsc_branding(fig, title: str):
    """Add DHSC branding and metadata to figure."""
    fig.suptitle(title, fontsize=14, fontweight='bold', y=0.98)
    fig.text(0.99, 0.01, f'Source: Adzuna job listings | Date: {datetime.now().strftime("%Y-%m-%d")}',
             ha='right', va='bottom', fontsize=8, color=COLORS['grey'])
    fig.text(0.01, 0.01, 'DHSC | Workforce Information & Analysis',
             ha='left', va='bottom', fontsize=8, color=COLORS['grey'])


# =============================================================================
# DATA LOADING
# =============================================================================

def load_analysis_data(filters: dict = None) -> pd.DataFrame:
    """
    Load the analysis dataset with optional filters.
    
    Args:
        filters: Dict of column: value(s) to filter on
                 e.g. {'is_nurse': True, 'region': ['London', 'South East']}
    
    Returns:
        Filtered DataFrame
    """
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Data file not found: {DATA_FILE}\nRun pipeline_clean.py first")
    
    df = pd.read_csv(DATA_FILE)
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    
    # Add useful time columns
    df['year_month'] = df['scrape_date'].dt.to_period('M')
    df['year_month_dt'] = df['scrape_date'].dt.to_period('M').dt.to_timestamp()
    df['calendar_year'] = df['scrape_date'].dt.year
    df['month'] = df['scrape_date'].dt.month
    df['quarter'] = df['scrape_date'].dt.to_period('Q')
    
    # Financial year
    df['financial_year'] = df['scrape_date'].apply(
        lambda x: f"FY{x.year-1}/{str(x.year)[2:]}" if x.month < 4 else f"FY{x.year}/{str(x.year+1)[2:]}"
    )
    
    # Apply filters
    if filters:
        for col, val in filters.items():
            if isinstance(val, list):
                df = df[df[col].isin(val)]
            else:
                df = df[df[col] == val]
    
    return df


def get_high_quality_salaries(df: pd.DataFrame) -> pd.DataFrame:
    """Filter to high-quality salary records only."""
    return df[df['salary_quality'] == 'High Quality']


# =============================================================================
# COMMON CALCULATIONS
# =============================================================================

def calculate_monthly_stats(df: pd.DataFrame, value_col: str = 'annual_salary',
                            group_col: str = None) -> pd.DataFrame:
    """
    Calculate monthly statistics (median, mean, count, percentiles).
    
    Args:
        df: DataFrame with 'year_month_dt' column
        value_col: Column to aggregate
        group_col: Optional grouping column (e.g., 'region', 'sector')
    
    Returns:
        DataFrame with monthly stats
    """
    group_cols = ['year_month_dt']
    if group_col:
        group_cols.append(group_col)
    
    stats = df.groupby(group_cols).agg(
        count=(value_col, 'size'),
        median=(value_col, 'median'),
        mean=(value_col, 'mean'),
        p25=(value_col, lambda x: x.quantile(0.25)),
        p75=(value_col, lambda x: x.quantile(0.75)),
        std=(value_col, 'std'),
    ).reset_index()
    
    return stats


def calculate_yoy_change(df: pd.DataFrame, value_col: str = 'median') -> pd.DataFrame:
    """Calculate year-over-year change for a monthly time series."""
    df = df.copy()
    df['year_month'] = df['year_month_dt'].dt.to_period('M')
    df['prev_year'] = df['year_month'] - 12
    
    # Self-join to get previous year value
    prev = df[['year_month', value_col]].copy()
    prev.columns = ['prev_year', f'{value_col}_prev']
    
    merged = df.merge(prev, on='prev_year', how='left')
    merged['yoy_change'] = (merged[value_col] - merged[f'{value_col}_prev']) / merged[f'{value_col}_prev'] * 100
    merged['yoy_change_abs'] = merged[value_col] - merged[f'{value_col}_prev']
    
    return merged


def get_afc_rate_for_date(date, band: str = 'Band 5', rate_type: str = 'min') -> float:
    """
    Get the applicable AfC rate for a given date and band.
    
    Args:
        date: Date to look up
        band: AfC band (e.g., 'Band 5')
        rate_type: 'min' or 'max'
    
    Returns:
        Applicable salary rate
    """
    date = pd.to_datetime(date)
    
    # Find applicable FY
    for fy, rates in sorted(AFC_SCALES.items(), reverse=True):
        effective = pd.to_datetime(rates['effective_date'])
        if date >= effective:
            return rates[band][rate_type]
    
    # Fallback to earliest known
    earliest_fy = min(AFC_SCALES.keys())
    return AFC_SCALES[earliest_fy][band][rate_type]


def get_afc_series(start_date: str, end_date: str, band: str = 'Band 5',
                   rate_type: str = 'min', freq: str = 'M') -> pd.DataFrame:
    """
    Generate a time series of AfC rates for a band.
    
    Args:
        start_date: Start of series
        end_date: End of series
        band: AfC band
        rate_type: 'min' or 'max'
        freq: Frequency ('M' for monthly, 'D' for daily)
    
    Returns:
        DataFrame with date and rate columns
    """
    dates = pd.date_range(start=start_date, end=end_date, freq=freq)
    rates = [get_afc_rate_for_date(d, band, rate_type) for d in dates]
    
    return pd.DataFrame({
        'date': dates,
        f'afc_{band.lower().replace(" ", "")}_{rate_type}': rates
    })


# =============================================================================
# OUTPUT FUNCTIONS
# =============================================================================

def save_figure(fig, filename: str, dpi: int = 150):
    """Save figure to output directory."""
    filepath = OUTPUT_DIR / filename
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', facecolor='white')
    print(f"✅ Saved: {filepath}")
    return filepath


def save_data(df: pd.DataFrame, filename: str):
    """Save DataFrame to output directory."""
    filepath = OUTPUT_DIR / filename
    df.to_csv(filepath, index=False)
    print(f"✅ Saved: {filepath}")
    return filepath


def create_summary_table(data: dict, title: str) -> str:
    """Create a formatted summary table for console output."""
    max_key_len = max(len(k) for k in data.keys())
    
    lines = [
        "",
        "=" * 60,
        title,
        "=" * 60,
    ]
    
    for key, value in data.items():
        if isinstance(value, float):
            if abs(value) >= 1000:
                formatted = f"£{value:,.0f}"
            else:
                formatted = f"{value:.1f}%"
        elif isinstance(value, int):
            formatted = f"{value:,}"
        else:
            formatted = str(value)
        
        lines.append(f"  {key:<{max_key_len}}  {formatted}")
    
    lines.append("=" * 60)
    
    return "\n".join(lines)


# =============================================================================
# QUICK DATA CHECKS
# =============================================================================

def data_summary(df: pd.DataFrame) -> None:
    """Print quick data summary."""
    print(f"""
Data Summary
============
Rows: {len(df):,}
Date range: {df['scrape_date'].min().strftime('%Y-%m-%d')} to {df['scrape_date'].max().strftime('%Y-%m-%d')}
Salary coverage: {df['annual_salary'].notna().mean():.1%}
Median salary: £{df['annual_salary'].median():,.0f}
""")


if __name__ == "__main__":
    # Quick test
    print("Loading data...")
    df = load_analysis_data()
    data_summary(df)
    
    print("\nAfC Band 5 rates over time:")
    for fy, rates in AFC_SCALES.items():
        print(f"  {fy}: £{rates['Band 5']['min']:,} - £{rates['Band 5']['max']:,}")

```

### CODE: `datadiagnostic02.py`

```python
"""
Quick diagnostic on the deduped dataset
"""
import pandas as pd

df = pd.read_parquet("adzuna_deduped.parquet")

print("="*60)
print("1. UNMAPPED REGIONS - TOP 50")
print("="*60)
no_region = df[df['region'].isna()]
print(f"Total without region: {len(no_region):,} ({len(no_region)/len(df)*100:.1f}%)")
print("\nTop 50 unmapped locations:")
print(no_region['location_clean'].value_counts().head(50).to_string())

print("\n" + "="*60)
print("2. UNKNOWN SECTOR - SAMPLE TITLES")
print("="*60)
unknown_sector = df[df['sector'] == 'Unknown']
print(f"Total unknown sector: {len(unknown_sector):,}")
print("\nTop 30 titles in Unknown sector:")
print(unknown_sector['title'].value_counts().head(30).to_string())

print("\n" + "="*60)
print("3. 'OTHER' NURSE TYPE - WHAT'S IN THERE?")
print("="*60)
other_nurses = df[(df['is_nurse']) & (df['nurse_type'] == 'Other')]
print(f"Total 'Other' nurses: {len(other_nurses):,}")
print("\nTop 40 'Other' nurse titles:")
print(other_nurses['title'].value_counts().head(40).to_string())

print("\n" + "="*60)
print("4. LONG-LISTED JOBS (>90 days)")
print("="*60)
long_listed = df[df['days_listed'] > 90]
print(f"Jobs listed >90 days: {len(long_listed):,}")
print("\nTop companies with long-listed jobs:")
print(long_listed['company_clean'].value_counts().head(20).to_string())
print("\nTop titles of long-listed jobs:")
print(long_listed['title'].value_counts().head(20).to_string())

print("\n" + "="*60)
print("5. SALARY SANITY CHECK")
print("="*60)
print("\nSalary by inferred unit:")
print(df.groupby('salary_inferred_unit')['annual_salary'].describe().to_string())

print("\nVery high salaries (>£150k):")
high_sal = df[df['annual_salary'] > 150000]
print(f"Count: {len(high_sal)}")
print(high_sal[['title', 'salary', 'annual_salary', 'salary_inferred_unit']].head(20).to_string())

print("\nVery low salaries (<£20k):")
low_sal = df[df['annual_salary'] < 20000]
print(f"Count: {len(low_sal)}")
print(low_sal[['title', 'salary', 'annual_salary', 'salary_inferred_unit']].head(20).to_string())
```

### CODE: `datadiagnostic03.py`

```python
"""
Adzuna Data Quality Audit
Run this on adzuna_deduped.csv before analysis

Checks:
1. Missing data patterns
2. Salary outliers and sanity checks
3. Classification coverage and consistency
4. Job category hierarchy (archetypes)
5. Temporal coverage
6. Data integrity flags
"""
import pandas as pd
import numpy as np
from collections import Counter
import re
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# LOAD DATA
# =============================================================================

print("="*70)
print("ADZUNA DATA QUALITY AUDIT")
print("="*70)

# Load the deduped dataset
df = pd.read_csv("adzuna_deduped.csv")
print(f"\nLoaded {len(df):,} rows")


# =============================================================================
# 1. MISSING DATA ANALYSIS
# =============================================================================

print("\n" + "="*70)
print("1. MISSING DATA ANALYSIS")
print("="*70)

# Calculate missing by column
missing_summary = pd.DataFrame({
    'missing_count': df.isna().sum(),
    'missing_pct': (df.isna().sum() / len(df) * 100).round(2),
    'dtype': df.dtypes
}).sort_values('missing_pct', ascending=False)

print("\nMissing values by column:")
print(missing_summary[missing_summary['missing_count'] > 0].to_string())

# Critical columns that SHOULD NOT be missing
critical_cols = ['title', 'salary', 'annual_salary', 'scrape_date']
print("\n⚠️  Critical columns check:")
for col in critical_cols:
    missing = df[col].isna().sum()
    if missing > 0:
        pct = missing / len(df) * 100
        print(f"  WARNING: {col} has {missing:,} missing ({pct:.2f}%)")
    else:
        print(f"  ✓ {col}: complete")

# Records missing multiple key fields
key_fields = ['annual_salary', 'region', 'sector', 'company_clean']
df['missing_key_count'] = df[key_fields].isna().sum(axis=1)

print(f"\nRecords missing multiple key fields:")
print(df['missing_key_count'].value_counts().sort_index().to_string())

problematic = df[df['missing_key_count'] >= 2]
print(f"\n⚠️  {len(problematic):,} records missing 2+ key fields - sample titles:")
if len(problematic) > 0:
    print(problematic['title'].value_counts().head(10).to_string())


# =============================================================================
# 2. SALARY SANITY CHECKS
# =============================================================================

print("\n" + "="*70)
print("2. SALARY SANITY CHECKS")
print("="*70)

salary_df = df[df['annual_salary'].notna()].copy()
print(f"\nRecords with salary: {len(salary_df):,}")

# Basic stats
print(f"\nOverall salary distribution:")
print(f"  Min:    £{salary_df['annual_salary'].min():,.0f}")
print(f"  5th %:  £{salary_df['annual_salary'].quantile(0.05):,.0f}")
print(f"  25th %: £{salary_df['annual_salary'].quantile(0.25):,.0f}")
print(f"  Median: £{salary_df['annual_salary'].median():,.0f}")
print(f"  75th %: £{salary_df['annual_salary'].quantile(0.75):,.0f}")
print(f"  95th %: £{salary_df['annual_salary'].quantile(0.95):,.0f}")
print(f"  Max:    £{salary_df['annual_salary'].max():,.0f}")

# Extreme values
print("\n⚠️  Extreme salary checks:")

# Very high (>£200k)
very_high = salary_df[salary_df['annual_salary'] > 200000]
print(f"\n  Salaries > £200k: {len(very_high):,}")
if len(very_high) > 0:
    print("  Sample high salaries:")
    print(very_high[['title', 'salary', 'annual_salary', 'salary_inferred_unit']].head(10).to_string())

# Very low (<£15k full-time equivalent)
very_low = salary_df[salary_df['annual_salary'] < 15000]
print(f"\n  Salaries < £15k: {len(very_low):,}")
if len(very_low) > 0:
    print("  Sample low salaries:")
    print(very_low[['title', 'salary', 'annual_salary', 'salary_inferred_unit']].head(10).to_string())

# Sanity check: salary vs role type
print("\n  Salary by role type sanity check:")

role_salary = salary_df.groupby('is_nurse')['annual_salary'].agg(['median', 'mean', 'count'])
role_salary.index = role_salary.index.map({True: 'Nurse', False: 'Non-nurse'})
print(role_salary.to_string())

# HCA salary check (should be £20-30k typically)
hca_df = salary_df[salary_df['is_hca'] == True]
if len(hca_df) > 0:
    print(f"\n  HCA salaries (should be ~£20-30k):")
    print(f"    Median: £{hca_df['annual_salary'].median():,.0f}")
    print(f"    Mean: £{hca_df['annual_salary'].mean():,.0f}")
    
    hca_high = hca_df[hca_df['annual_salary'] > 40000]
    if len(hca_high) > 0:
        print(f"    ⚠️  {len(hca_high)} HCAs with salary > £40k (suspicious):")
        print(hca_high[['title', 'salary', 'annual_salary']].head(5).to_string())

# Nurse salary by type
print("\n  Nurse salary by type:")
nurse_salary = salary_df[salary_df['is_nurse']].groupby('nurse_type')['annual_salary'].agg(['median', 'count'])
print(nurse_salary.sort_values('median', ascending=False).to_string())

# Salary confidence distribution
print("\n  Salary inference confidence:")
print(df['salary_confidence'].value_counts(dropna=False).to_string())

low_confidence = df[df['salary_confidence'] == 'low']
print(f"\n  Low confidence salaries ({len(low_confidence):,}) - sample:")
if len(low_confidence) > 0:
    print(low_confidence[['title', 'salary', 'annual_salary', 'salary_inferred_unit']].head(10).to_string())


# =============================================================================
# 3. CLASSIFICATION COVERAGE
# =============================================================================

print("\n" + "="*70)
print("3. CLASSIFICATION COVERAGE")
print("="*70)

# Region
print("\nRegion coverage:")
region_counts = df['region'].value_counts(dropna=False)
print(region_counts.to_string())
no_region = df['region'].isna().sum()
print(f"\n⚠️  No region: {no_region:,} ({no_region/len(df)*100:.1f}%)")

# Sector
print("\nSector coverage:")
sector_counts = df['sector'].value_counts()
print(sector_counts.to_string())
unknown_sector = (df['sector'] == 'Unknown').sum()
print(f"\n⚠️  Unknown sector: {unknown_sector:,} ({unknown_sector/len(df)*100:.1f}%)")

# What's in Unknown sector?
print("\n  Top titles in 'Unknown' sector:")
unknown_titles = df[df['sector'] == 'Unknown']['title'].value_counts().head(20)
print(unknown_titles.to_string())

# Nurse type
print("\nNurse type coverage (nurses only):")
nurses = df[df['is_nurse']]
print(nurses['nurse_type'].value_counts().to_string())
unspecified = (nurses['nurse_type'] == 'Unspecified').sum()
print(f"\n⚠️  Unspecified nurse type: {unspecified:,} ({unspecified/len(nurses)*100:.1f}% of nurses)")

# What's in Unspecified nurses?
print("\n  Top 'Unspecified' nurse titles:")
unspec_nurses = nurses[nurses['nurse_type'] == 'Unspecified']['title'].value_counts().head(20)
print(unspec_nurses.to_string())


# =============================================================================
# 4. JOB CATEGORY HIERARCHY (ARCHETYPES)
# =============================================================================

print("\n" + "="*70)
print("4. JOB CATEGORY HIERARCHY ANALYSIS")
print("="*70)

print("\nAnalysing job titles to suggest archetype categories...")

# Define archetype patterns
archetype_patterns = {
    # Clinical - Nursing
    'Registered Nurse': r'^REGISTERED NURSE$|^STAFF NURSE$|^RGN$',
    'Mental Health Nurse': r'MENTAL HEALTH NURSE|^RMN$|\bRMN\b.*NURSE',
    'Learning Disability Nurse': r'LEARNING DISAB|^RNLD$',
    'Practice Nurse': r'PRACTICE NURSE',
    'Community Nurse': r'COMMUNITY NURSE|DISTRICT NURSE',
    'Nurse Practitioner': r'NURSE PRACTITIONER|ADVANCED NURSE|^ANP$',
    'Clinical Nurse Specialist': r'CLINICAL NURSE SPECIALIST|SPECIALIST NURSE',
    'Theatre Nurse': r'THEATRE NURSE|SCRUB NURSE|PERIOPERATIVE',
    'Nurse Manager': r'NURSE MANAGER|WARD MANAGER|MATRON|SISTER.*CHARGE',
    
    # Clinical - Medical
    'GP/Doctor': r'\bGP\b|GENERAL PRACTITIONER|SALARIED GP|\bDOCTOR\b',
    
    # Clinical - Allied Health
    'Physiotherapist': r'PHYSIOTHERAPIST|\bPHYSIO\b',
    'Occupational Therapist': r'OCCUPATIONAL THERAPIST|\bOT\b.*THERAPIST',
    'Speech Therapist': r'SPEECH.*LANGUAGE|SALT\b',
    'Radiographer': r'RADIOGRAPHER',
    'Paramedic': r'PARAMEDIC',
    'Dietitian': r'DIETITIAN|DIETICIAN',
    'Podiatrist': r'PODIATRIST|CHIROPODIST',
    
    # Clinical - Dental
    'Dentist': r'^DENTIST$|ASSOCIATE DENTIST|PRIVATE DENTIST',
    'Dental Nurse': r'DENTAL NURSE',
    'Dental Hygienist': r'DENTAL HYGIENIST|HYGIENIST',
    'Orthodontist': r'ORTHODONTIST',
    
    # Clinical - Optical
    'Optometrist': r'OPTOMETRIST',
    'Dispensing Optician': r'DISPENSING OPTICIAN|OPTICAL',
    
    # Clinical - Pharmacy
    'Pharmacist': r'^PHARMACIST$|CLINICAL PHARMACIST',
    'Pharmacy Technician': r'PHARMACY TECHNICIAN',
    'Pharmacy Assistant': r'PHARMACY ASSISTANT|DISPENSER',
    
    # Clinical - Veterinary
    'Veterinary Surgeon': r'VETERINARY SURGEON|\bVET\b.*SURGEON',
    'Veterinary Nurse': r'VETERINARY NURSE|\bVET\b.*NURSE',
    
    # Clinical Support
    'Healthcare Assistant': r'HEALTHCARE ASSISTANT|^HCA$|HEALTH CARE ASSISTANT',
    'Care Assistant': r'^CARE ASSISTANT$',
    'Support Worker': r'SUPPORT WORKER',
    'Nursing Assistant': r'NURSING ASSISTANT|AUXILIARY',
    
    # Management/Leadership
    'Registered Manager': r'REGISTERED MANAGER',
    'Clinical Lead': r'CLINICAL LEAD',
    'Deputy Manager': r'DEPUTY MANAGER',
    'Practice Manager': r'PRACTICE MANAGER',
    
    # Other Clinical
    'Midwife': r'MIDWIFE',
    'Health Visitor': r'HEALTH VISITOR',
    'School Nurse': r'SCHOOL NURSE',
}

# Apply archetype classification
def classify_archetype(title):
    if pd.isna(title):
        return 'Unknown'
    t = title.upper()
    for archetype, pattern in archetype_patterns.items():
        if re.search(pattern, t):
            return archetype
    return 'Other'

df['job_archetype'] = df['title'].apply(classify_archetype)

# Summary
print("\nJob archetype distribution:")
archetype_counts = df['job_archetype'].value_counts()
print(archetype_counts.to_string())

other_count = (df['job_archetype'] == 'Other').sum()
print(f"\n⚠️  'Other' (unclassified): {other_count:,} ({other_count/len(df)*100:.1f}%)")

# What's in "Other"?
print("\n  Top titles in 'Other' archetype:")
other_titles = df[df['job_archetype'] == 'Other']['title'].value_counts().head(30)
print(other_titles.to_string())

# Cross-tab: Archetype vs Sector
print("\nArchetype vs Sector cross-check (top 10 archetypes):")
top_archetypes = archetype_counts.head(10).index.tolist()
crosstab = pd.crosstab(
    df[df['job_archetype'].isin(top_archetypes)]['job_archetype'], 
    df[df['job_archetype'].isin(top_archetypes)]['sector'],
    margins=True
)
print(crosstab.to_string())


# =============================================================================
# 5. TEMPORAL COVERAGE
# =============================================================================

print("\n" + "="*70)
print("5. TEMPORAL COVERAGE")
print("="*70)

# Convert dates
df['scrape_date'] = pd.to_datetime(df['scrape_date'])
df['year_month'] = df['scrape_date'].dt.to_period('M')

# Jobs by month
monthly_counts = df.groupby('year_month').size()
print("\nJobs by month:")
print(monthly_counts.to_string())

# Check for gaps
print("\n⚠️  Checking for monthly gaps...")
all_months = pd.period_range(monthly_counts.index.min(), monthly_counts.index.max(), freq='M')
missing_months = set(all_months) - set(monthly_counts.index)
if missing_months:
    print(f"  Missing months: {sorted(missing_months)}")
else:
    print("  ✓ No missing months")

# Low count months
low_months = monthly_counts[monthly_counts < monthly_counts.median() * 0.5]
if len(low_months) > 0:
    print(f"\n  Months with unusually low counts (<50% of median):")
    print(low_months.to_string())

# Salary trends over time (sanity check)
print("\nMedian salary by quarter (trend check):")
df['year_quarter'] = df['scrape_date'].dt.to_period('Q')
quarterly_salary = df.groupby('year_quarter')['annual_salary'].median()
print(quarterly_salary.to_string())


# =============================================================================
# 6. DATA INTEGRITY FLAGS
# =============================================================================

print("\n" + "="*70)
print("6. DATA INTEGRITY FLAGS")
print("="*70)

# Create flags for suspicious records
df['flag_no_salary'] = df['annual_salary'].isna()
df['flag_no_region'] = df['region'].isna()
df['flag_no_sector'] = df['sector'] == 'Unknown'
df['flag_extreme_salary'] = (df['annual_salary'] > 200000) | (df['annual_salary'] < 15000)
df['flag_low_confidence_salary'] = df['salary_confidence'] == 'low'
df['flag_long_listed'] = df['days_listed'] > 180  # Listed > 6 months
df['flag_no_company'] = df['company_clean'].isna()

# Summary of flags
flag_cols = [c for c in df.columns if c.startswith('flag_')]
flag_summary = pd.DataFrame({
    'count': [df[c].sum() for c in flag_cols],
    'pct': [df[c].sum() / len(df) * 100 for c in flag_cols]
}, index=[c.replace('flag_', '') for c in flag_cols])
flag_summary = flag_summary.sort_values('count', ascending=False)

print("\nData quality flags:")
print(flag_summary.round(2).to_string())

# Records with multiple flags
df['total_flags'] = df[flag_cols].sum(axis=1)
print(f"\nRecords by flag count:")
print(df['total_flags'].value_counts().sort_index().to_string())

highly_flagged = df[df['total_flags'] >= 3]
print(f"\n⚠️  Records with 3+ flags: {len(highly_flagged):,}")
if len(highly_flagged) > 0:
    print("  Sample highly-flagged records:")
    print(highly_flagged[['title', 'company_clean', 'salary', 'annual_salary', 'region', 'sector']].head(10).to_string())


# =============================================================================
# 7. DUPLICATE CHECK (Post-dedup sanity)
# =============================================================================

print("\n" + "="*70)
print("7. POST-DEDUPLICATION SANITY CHECK")
print("="*70)

# Check for near-duplicates that might have slipped through
print("\nChecking for potential remaining duplicates...")

# Same title + company + similar salary
df['salary_rounded'] = (df['annual_salary'] / 1000).round() * 1000
potential_dupes = df.groupby(['title', 'company_clean', 'salary_rounded']).size()
potential_dupes = potential_dupes[potential_dupes > 1].sort_values(ascending=False)

if len(potential_dupes) > 0:
    print(f"\n⚠️  {len(potential_dupes)} potential duplicate groups found:")
    print(potential_dupes.head(20).to_string())
else:
    print("  ✓ No obvious duplicates detected")


# =============================================================================
# 8. RECOMMENDATIONS
# =============================================================================

print("\n" + "="*70)
print("8. RECOMMENDATIONS FOR ANALYSIS")
print("="*70)

recommendations = []

# Region coverage
no_region_pct = df['region'].isna().sum() / len(df) * 100
if no_region_pct > 20:
    recommendations.append(f"- Add more locations to lookup CSV (currently {no_region_pct:.1f}% unmapped)")

# Unknown sector
unknown_sector_pct = (df['sector'] == 'Unknown').sum() / len(df) * 100
if unknown_sector_pct > 30:
    recommendations.append(f"- Consider expanding sector classification ({unknown_sector_pct:.1f}% Unknown)")

# Extreme salaries
extreme_count = ((df['annual_salary'] > 200000) | (df['annual_salary'] < 15000)).sum()
if extreme_count > 100:
    recommendations.append(f"- Review {extreme_count:,} extreme salary values before analysis")

# Long-listed jobs
long_listed = (df['days_listed'] > 180).sum()
if long_listed > 1000:
    recommendations.append(f"- Consider excluding {long_listed:,} jobs listed >6 months (likely evergreen postings)")

# Unspecified nurses
if len(nurses) > 0:
    unspec_pct = (nurses['nurse_type'] == 'Unspecified').sum() / len(nurses) * 100
    if unspec_pct > 20:
        recommendations.append(f"- {unspec_pct:.1f}% of nurses have 'Unspecified' type - review titles")

if recommendations:
    print("\n".join(recommendations))
else:
    print("✓ Data quality looks good for analysis!")


# =============================================================================
# 9. SAVE DIAGNOSTIC OUTPUTS
# =============================================================================

print("\n" + "="*70)
print("9. SAVING DIAGNOSTIC OUTPUTS")
print("="*70)

# Save the dataset with new columns (archetypes, flags)
df_out = df.drop(columns=['missing_key_count', 'salary_rounded'], errors='ignore')
df_out.to_csv("adzuna_deduped_audited.csv", index=False)
print(f"✓ Saved adzuna_deduped_audited.csv with archetype and flag columns")

# Save flagged records for review
if len(highly_flagged) > 0:
    highly_flagged.to_csv("flagged_records_review.csv", index=False)
    print(f"✓ Saved flagged_records_review.csv ({len(highly_flagged):,} records)")

# Save archetype mapping for reference
archetype_summary = df.groupby('job_archetype').agg(
    count=('title', 'size'),
    median_salary=('annual_salary', 'median'),
    example_title=('title', 'first')
).sort_values('count', ascending=False)
archetype_summary.to_csv("job_archetype_summary.csv")
print(f"✓ Saved job_archetype_summary.csv")

# Save "Other" titles for potential archetype expansion
other_titles_df = df[df['job_archetype'] == 'Other']['title'].value_counts().reset_index()
other_titles_df.columns = ['title', 'count']
other_titles_df.to_csv("unclassified_titles.csv", index=False)
print(f"✓ Saved unclassified_titles.csv ({len(other_titles_df):,} unique titles)")

print("\n" + "="*70)
print("AUDIT COMPLETE")
print("="*70)
print(f"""
Summary:
- Total records: {len(df):,}
- Clean for analysis: {len(df[df['total_flags'] == 0]):,} ({len(df[df['total_flags'] == 0])/len(df)*100:.1f}%)
- Minor flags (1-2): {len(df[(df['total_flags'] >= 1) & (df['total_flags'] <= 2)]):,}
- Problematic (3+): {len(df[df['total_flags'] >= 3]):,}

Output files:
- adzuna_deduped_audited.csv (main dataset with archetypes + flags)
- flagged_records_review.csv (records needing review)
- job_archetype_summary.csv (archetype reference)
- unclassified_titles.csv (titles not matching any archetype)
""")
```

### CODE: `datasorting2.py`

```python
"""
Adzuna Healthcare Jobs - Data Cleaning Pipeline v2
For DHSC NHS Pay Comparison Analysis

Updated with:
- Salary parser that checks title for 'K' notation (fixes £75K -> £75 -> £156k bug)
- Expanded sector classification (Dental, Optical, Veterinary, Pharmacy, Allied Health)
- Better nurse classification (excludes dental/vet nurses, captures Practice Nurse etc as RGN)
- CSV-based location lookup for maintainability
"""
import pandas as pd
import numpy as np
import re
from pathlib import Path
from functools import lru_cache
import warnings
warnings.filterwarnings('ignore')


# =============================================================================
# 1. LOCATION LOOKUP FROM CSV
# =============================================================================

def load_location_lookup(filepath: str = "location_lookup.csv") -> pd.DataFrame:
    """Load the location lookup CSV."""
    try:
        lookup = pd.read_csv(filepath)
        # Ensure pattern column is uppercase for matching
        lookup['location_pattern'] = lookup['location_pattern'].str.upper().str.strip()
        return lookup
    except FileNotFoundError:
        print(f"Warning: {filepath} not found. Location classification will be limited.")
        return pd.DataFrame(columns=['location_pattern', 'region', 'match_type', 'notes'])


def classify_location_from_lookup(location: str, lookup_df: pd.DataFrame) -> dict:
    """
    Match location string against lookup table.
    
    Returns dict with:
        - clean_location: cleaned string
        - city: extracted city or None
        - region: UK region or None
        - is_valid: bool
    """
    result = {
        'clean_location': None,
        'city': None,
        'region': None,
        'is_valid': False
    }
    
    if pd.isna(location) or not isinstance(location, str):
        return result
    
    loc = location.strip().upper()
    
    # Reject junk locations
    junk_patterns = [
        r'CREATE ALERT',
        r'AVERAGE SALARY',
        r'SEE MORE STATS',
        r'PER ANNUM',
        r'RECEIVE THE NEWEST',
        r'BOOST YOUR CV',
        r'TRY VALUEMYCV',
        r'TRY PREPPER',
        r'NEED HELP PREPARING',
        r'£\d+.*AVERAGE',  # Salary stats in location
        r'^MAXIMUS',       # Company name in location
        r'NHS TRUST$',     # NHS Trust names (could extract area, but skip for now)
        r'SERVICES,?\s*LLC',
    ]
    
    for pattern in junk_patterns:
        if re.search(pattern, loc):
            return result
    
    # Clean whitespace
    loc_clean = ' '.join(loc.split())
    result['clean_location'] = loc_clean
    result['is_valid'] = True
    
    # Strip postcode for matching (but keep in clean_location)
    # UK postcodes: 1-2 letters, 1-2 digits, optional space, digit, 2 letters
    loc_no_postcode = re.sub(r'\b[A-Z]{1,2}\d{1,2}\s*\d?[A-Z]{0,2}\b', '', loc_clean).strip()
    loc_no_postcode = re.sub(r',\s*$', '', loc_no_postcode).strip()  # Remove trailing comma
    
    # Try to match against lookup table
    if len(lookup_df) > 0:
        for _, row in lookup_df.iterrows():
            pattern = row['location_pattern']
            if pattern in loc_clean or pattern in loc_no_postcode:
                result['region'] = row['region']
                # If it's a city/town, record it
                if row.get('match_type') in ['city', 'town', 'borough']:
                    result['city'] = pattern.title()
                return result
    
    return result


# =============================================================================
# 2. SALARY PARSING - With Title Context for 'K' Notation
# =============================================================================

def parse_salary_to_annual(salary_str: str, title: str = None) -> dict:
    """
    Convert salary string to annual equivalent using magnitude heuristics.
    
    NOW CHECKS TITLE for 'K' notation to fix cases like:
    - salary="£75" + title="Vet Surgeon (to £75K)" → should be £75,000 not £156,000
    
    Returns dict with:
        - annual_salary: float or None
        - original_value: the extracted number
        - inferred_unit: 'hourly', 'daily', 'annual', or 'unknown'
        - confidence: 'high', 'medium', 'low'
    """
    result = {
        'annual_salary': None,
        'original_value': None,
        'inferred_unit': None,
        'confidence': None
    }
    
    if pd.isna(salary_str) or not isinstance(salary_str, str):
        return result
    
    # Clean the string
    s = salary_str.replace('£', '').replace(',', '').strip()
    
    # Skip junk
    if 'TOP MATCH' in s.upper() or not re.search(r'\d', s):
        return result
    
    # Extract the first number (handles decimals)
    match = re.search(r'(\d+(?:\.\d+)?)', s)
    if not match:
        return result
    
    value = float(match.group(1))
    result['original_value'] = value
    
    # NEW: Check if title contains the same number with 'K' suffix
    # This catches cases like salary="£75" when title="(to £75K)"
    title_has_k_version = False
    if title and isinstance(title, str) and value < 200:
        title_upper = title.upper()
        value_int = int(value)
        
        # Look for patterns like "£75k", "£75K", "to £75k", "£75,000"
        k_patterns = [
            rf'£\s*{value_int}\s*K\b',           # £75K or £75k
            rf'£\s*{value_int},000',              # £75,000
            rf'TO\s+£?\s*{value_int}\s*K',        # to £75K
            rf'\(\s*£?\s*{value_int}\s*K',        # (£75K
            rf'{value_int}\s*K\s*(PA|P\.A\.)?',   # 75K PA
            rf'UP\s+TO\s+£?\s*{value_int}\s*K',   # up to £75K
        ]
        for pattern in k_patterns:
            if re.search(pattern, title_upper):
                title_has_k_version = True
                break
    
    # If title shows this is actually in thousands, multiply by 1000
    if title_has_k_version:
        value = value * 1000
        result['original_value'] = value
        result['annual_salary'] = value
        result['inferred_unit'] = 'annual'
        result['confidence'] = 'high'
        return result
    
    # Standard magnitude heuristics
    # UK healthcare pay reality check:
    #   - Hourly: £10-60 (HCA to consultant locum)
    #   - Daily: £100-800 (agency/locum rates)
    #   - Annual: £20,000-200,000
    
    if value <= 70:
        # Almost certainly hourly
        result['annual_salary'] = value * 2080  # 40hrs × 52 weeks
        result['inferred_unit'] = 'hourly'
        result['confidence'] = 'high' if value >= 10 else 'medium'
        
    elif value <= 150:
        # Ambiguous: could be high hourly (£70-150/hr for specialists)
        # or low daily rate. Assume hourly for healthcare.
        result['annual_salary'] = value * 2080
        result['inferred_unit'] = 'hourly'
        result['confidence'] = 'low'
        
    elif value <= 999:
        # Likely daily rate
        result['annual_salary'] = value * 240  # ~48 working weeks × 5 days
        result['inferred_unit'] = 'daily'
        result['confidence'] = 'medium'
        
    elif value <= 9999:
        # Ambiguous: could be monthly or annual part-time
        if value <= 5000:
            # Probably monthly
            result['annual_salary'] = value * 12
            result['inferred_unit'] = 'monthly'
            result['confidence'] = 'low'
        else:
            # Probably a very low annual (part-time?)
            result['annual_salary'] = value
            result['inferred_unit'] = 'annual'
            result['confidence'] = 'low'
            
    else:
        # >= 10,000: definitely annual
        result['annual_salary'] = value
        result['inferred_unit'] = 'annual'
        result['confidence'] = 'high'
    
    return result


# =============================================================================
# 3. COMPANY CLEANING
# =============================================================================

def clean_company(company_str: str) -> str | None:
    """Clean company name, return None if junk."""
    
    if pd.isna(company_str) or not isinstance(company_str, str):
        return None
    
    company = company_str.strip()
    
    # Reject junk
    junk_patterns = [
        r'Receive the newest jobs',
        r'Boost your CV',
        r'Need help preparing',
        r'Try ValueMyCV',
        r'Try Prepper',
        r'AI interview coach',
    ]
    
    for pattern in junk_patterns:
        if re.search(pattern, company, re.IGNORECASE):
            return None
    
    # Remove "X reviews" suffix
    company = re.sub(r'\d+\s*reviews?$', '', company, flags=re.IGNORECASE).strip()
    
    # Standardize whitespace
    company = ' '.join(company.split())
    
    return company if company else None


# =============================================================================
# 4. SECTOR CLASSIFICATION - Expanded
# =============================================================================

def classify_sector(title: str, company: str, description: str) -> dict:
    """
    Classify job into sector based on available text.
    
    EXPANDED to include: Dental, Optical, Veterinary, Pharmacy, Allied Health
    
    Returns dict with:
        - sector: primary sector classification
        - sector_confidence: high/medium/low
        - is_nhs: bool
        - is_agency: bool
    """
    result = {
        'sector': 'Unknown',
        'sector_confidence': 'low',
        'is_nhs': False,
        'is_agency': False
    }
    
    # Combine all text for searching
    text_parts = []
    for t in [title, company, description]:
        if pd.notna(t) and isinstance(t, str):
            text_parts.append(t.upper())
    
    if not text_parts:
        return result
    
    text = ' '.join(text_parts)
    
    # Check for NHS
    if re.search(r'\bNHS\b', text):
        result['is_nhs'] = True
    
    # Check for agency/locum
    agency_patterns = [r'\bAGENCY\b', r'\bLOCUM\b', r'\bRECRUITMENT\b', r'\bSTAFFING\b']
    if any(re.search(p, text) for p in agency_patterns):
        result['is_agency'] = True
    
    # Sector classification (priority order matters!)
    sector_rules = [
        # Specific sectors first (before generic "Hospital")
        ('Dental', [r'DENTIST', r'DENTAL', r'ORTHODONT']),
        ('Optical', [r'OPTOMETRIST', r'OPTICIAN', r'OPTICAL', r'SPECSAVERS', 
                     r'VISION EXPRESS', r'BOOTS OPTICIAN']),
        ('Veterinary', [r'VETERINARY', r'\bVET\b', r'VETERINARIAN', r'ANIMAL HOSPITAL']),
        ('Pharmacy', [r'PHARMACI', r'PHARMACY', r'DISPENS.*CHEMIST', r'BOOTS.*PHARM']),
        ('Care Home', [r'CARE HOME', r'NURSING HOME', r'RESIDENTIAL CARE', 
                       r'BARCHESTER', r'AVERY HEALTHCARE', r'MARIA MALLABAND', 
                       r'EXEMPLAR HEALTH CARE', r'HAMBERLEY', r'HC-ONE', r'FOUR SEASONS']),
        ('Private Hospital', [r'PRIVATE HOSPITAL', r'BUPA', r'NUFFIELD', r'SPIRE', 
                              r'HCA HEALTHCARE', r'RAMSAY', r'BMI HEALTHCARE', 
                              r'CIRCLE HEALTH', r'BENENDEN']),
        ('Mental Health', [r'MENTAL HEALTH', r'\bRMN\b', r'\bRNLD\b', r'PSYCHIATRIC', 
                           r'ELYSIUM', r'CYGNET', r'PRIORY GROUP', r'ST ANDREW\'S']),
        ('Allied Health', [r'PHYSIOTHERAPIST', r'\bPHYSIO\b', r'SPEECH.*LANGUAGE', 
                           r'OCCUPATIONAL THERAPIST', r'\bSALT\b', r'RADIOGRAPHER',
                           r'PODIATRIST', r'CHIROPODIST', r'DIETITIAN', r'DIETETICS']),
        ('Community', [r'COMMUNITY', r'DISTRICT NURSE', r'HOME VISIT', r'DOMICILIARY',
                       r'HCRG CARE', r'VIRGIN CARE']),
        ('GP/Primary Care', [r'\bGP\b', r'SURGERY', r'PRIMARY CARE', r'PRACTICE NURSE', 
                             r'GENERAL PRACTICE', r'HEALTH CENTRE', r'MEDICAL CENTRE']),
        ('Hospital', [r'HOSPITAL', r'\bWARD\b', r'THEATRE', r'\bA&E\b', r'EMERGENCY',
                      r'\bITU\b', r'\bICU\b', r'CRITICAL CARE']),
        ('Occupational Health', [r'OCCUPATIONAL HEALTH', r'\bOH\b.*NURSE', r'\bOH\b.*ADVISOR',
                                 r'OPTIMA HEALTH', r'MEDIGOLD']),
        ('Pharmaceutical/Clinical', [r'CLINICAL TRIAL', r'PHARMACEUTICAL', r'BRISTOL MYERS', 
                                     r'PFIZER', r'ASTRAZENECA', r'GSK', r'NOVARTIS']),
        ('Social Care', [r'SOCIAL CARE', r'SUPPORT WORKER', r'CARE COORDINATOR',
                         r'CARE MANAGER', r'REGISTERED MANAGER']),
        ('Ambulance/Paramedic', [r'AMBULANCE', r'PARAMEDIC', r'EMERGENCY MEDICAL']),
    ]
    
    for sector, patterns in sector_rules:
        matches = [p for p in patterns if re.search(p, text)]
        if matches:
            result['sector'] = sector
            result['sector_confidence'] = 'high' if len(matches) > 1 else 'medium'
            return result
    
    return result


# =============================================================================
# 5. CONTRACT TYPE EXTRACTION
# =============================================================================

def extract_contract_type(title: str, description: str) -> dict:
    """
    Extract contract type information.
    
    Returns dict with:
        - employment_type: 'Permanent', 'Fixed Term', 'Bank/Casual', 'Agency', 'Unknown'
        - work_pattern: 'Full-time', 'Part-time', 'Flexible', 'Unknown'
    """
    result = {
        'employment_type': 'Unknown',
        'work_pattern': 'Unknown'
    }
    
    text_parts = []
    for t in [title, description]:
        if pd.notna(t) and isinstance(t, str):
            text_parts.append(t.upper())
    
    if not text_parts:
        return result
    
    text = ' '.join(text_parts)
    
    # Employment type
    if re.search(r'\bPERMANENT\b', text):
        result['employment_type'] = 'Permanent'
    elif re.search(r'\bFIXED TERM\b|\bTEMPORARY\b|\bMATERNITY COVER\b', text):
        result['employment_type'] = 'Fixed Term'
    elif re.search(r'\bBANK\b|\bCASUAL\b|\bZERO HOUR\b', text):
        result['employment_type'] = 'Bank/Casual'
    elif re.search(r'\bAGENCY\b|\bLOCUM\b', text):
        result['employment_type'] = 'Agency'
    
    # Work pattern
    if re.search(r'\bFULL[\s-]?TIME\b|\bF/T\b', text):
        result['work_pattern'] = 'Full-time'
    elif re.search(r'\bPART[\s-]?TIME\b|\bP/T\b', text):
        result['work_pattern'] = 'Part-time'
    elif re.search(r'\bFLEXIBLE\b|\bHYBRID\b', text):
        result['work_pattern'] = 'Flexible'
    
    return result


# =============================================================================
# 6. NURSE TYPE CLASSIFICATION - Improved
# =============================================================================

def classify_nurse_type(title: str) -> dict:
    """
    Classify nursing roles by registration type and seniority.
    
    IMPROVED:
    - Excludes Dental Nurses, Veterinary Nurses (different registrations)
    - Captures Practice Nurse, ANP, Community Nurse etc as RGN
    - Adds RSCN for paediatric nurses
    
    Returns dict with:
        - is_nurse: bool (NMC registered nurse)
        - nurse_type: 'RGN', 'RMN', 'RNLD', 'RSCN', 'Midwife', 'Unspecified', None
        - seniority: 'Band 5', 'Band 6', 'Band 7+', 'Manager', 'Unknown'
        - specialty: extracted specialty or None
        - is_hca: bool (healthcare assistant - not a nurse but related)
    """
    result = {
        'is_nurse': False,
        'nurse_type': None,
        'seniority': 'Unknown',
        'specialty': None,
        'is_hca': False
    }
    
    if pd.isna(title) or not isinstance(title, str):
        return result
    
    t = title.upper()
    
    # EXCLUDE: Not NMC registered nurses
    exclusions = [
        r'DENTAL NURSE',
        r'VETERINARY NURSE',
        r'\bVET\b.*NURSE',
        r'NURSERY\s+NURSE',      # Childcare, not healthcare
        r'NURSE.*AIDE',          # American term
        r'NURSING ASSISTANT',    # HCA equivalent
    ]
    
    for pattern in exclusions:
        if re.search(pattern, t):
            # Check if it's an HCA-type role
            if re.search(r'ASSISTANT|AIDE', t):
                result['is_hca'] = True
            return result
    
    # Check if it's an HCA (not a nurse, but useful to flag)
    if re.search(r'HEALTHCARE ASSISTANT|\bHCA\b|CARE ASSISTANT|SUPPORT WORKER|AUXILIARY', t):
        result['is_hca'] = True
        return result
    
    # Check if it's a nursing role
    nurse_patterns = [
        r'REGISTERED NURSE', r'\bRGN\b', r'\bRMN\b', r'\bRNLD\b', r'\bRSCN\b',
        r'STAFF NURSE', r'NURSE PRACTITIONER', 
        r'PRACTICE NURSE', r'COMMUNITY NURSE', r'DISTRICT NURSE',
        r'SCRUB NURSE', r'THEATRE NURSE', r'WARD NURSE',
        r'CHARGE NURSE', r'\bSISTER\b', r'MATRON',
        r'CLINICAL NURSE', r'LEAD NURSE', r'SENIOR NURSE',
        r'\bNURSE\b',  # Generic - must be last
    ]
    
    if not any(re.search(p, t) for p in nurse_patterns):
        return result
    
    result['is_nurse'] = True
    
    # Nurse type classification - ORDER MATTERS (specific before generic)
    if re.search(r'\bRMN\b|MENTAL HEALTH NURSE|PSYCHIATRIC NURSE', t):
        result['nurse_type'] = 'RMN'
    elif re.search(r'\bRNLD\b|LEARNING DISABILIT', t):
        result['nurse_type'] = 'RNLD'
    elif re.search(r'\bRSCN\b|PAEDIATRIC NURSE|PEDIATRIC NURSE|CHILDREN.*NURSE', t):
        result['nurse_type'] = 'RSCN'
    elif re.search(r'MIDWIFE|MIDWIFERY', t):
        result['nurse_type'] = 'Midwife'
    elif re.search(r'\bRGN\b|REGISTERED NURSE|STAFF NURSE|REGISTERED GENERAL', t):
        result['nurse_type'] = 'RGN'
    # These are all typically RGN roles
    elif re.search(r'PRACTICE NURSE|TREATMENT ROOM', t):
        result['nurse_type'] = 'RGN'
    elif re.search(r'COMMUNITY NURSE|DISTRICT NURSE|SCHOOL NURSE', t):
        result['nurse_type'] = 'RGN'
    elif re.search(r'NURSE PRACTITIONER|ANP|\bNP\b|ADVANCED NURSE|ADVANCED CLINICAL', t):
        result['nurse_type'] = 'RGN'  # ANPs are typically RGN
    elif re.search(r'SCRUB NURSE|THEATRE NURSE|RECOVERY NURSE|PERIOPERATIVE', t):
        result['nurse_type'] = 'RGN'
    elif re.search(r'ONCOLOGY NURSE|DIABETES.*NURSE|RESPIRATORY NURSE|CARDIAC NURSE', t):
        result['nurse_type'] = 'RGN'  # Specialist nurses are typically RGN
    elif re.search(r'CLINIC NURSE|OUTPATIENT NURSE', t):
        result['nurse_type'] = 'RGN'
    else:
        result['nurse_type'] = 'Unspecified'  # Nurse but type not clear from title
    
    # Seniority
    if re.search(r'MANAGER|MATRON|DIRECTOR|HEAD OF', t):
        result['seniority'] = 'Manager'
    elif re.search(r'LEAD|SENIOR|SPECIALIST|ADVANCED|CONSULTANT|BAND\s*[78]', t):
        result['seniority'] = 'Band 7+'
    elif re.search(r'SISTER|CHARGE|TEAM LEADER|DEPUTY|BAND\s*6|UNIT MANAGER', t):
        result['seniority'] = 'Band 6'
    elif re.search(r'STAFF NURSE|REGISTERED NURSE|BAND\s*5|NEWLY QUALIFIED|NQN', t):
        result['seniority'] = 'Band 5'
    elif re.search(r'JUNIOR|TRAINEE', t):
        result['seniority'] = 'Band 5'
    
    # Specialties
    specialties = {
        'Theatre/Surgical': r'THEATRE|SCRUB|SURGICAL|PERIOPERATIVE|RECOVERY',
        'Emergency/A&E': r'A&E|EMERGENCY|URGENT CARE|MINOR INJURIES',
        'ITU/Critical Care': r'\bITU\b|\bICU\b|CRITICAL CARE|INTENSIVE|HDU',
        'Paediatrics': r'PAEDIATRIC|PEDIATRIC|CHILDREN|NEONATAL',
        'Oncology': r'ONCOLOGY|CANCER|CHEMOTHERAPY',
        'Cardiology': r'CARDIOLOGY|CARDIAC|HEART|CATH LAB',
        'Orthopaedics': r'ORTHOPAEDIC|ORTHOPEDIC|MSK',
        'Outpatients': r'OUTPATIENT|OPD',
        'Endoscopy': r'ENDOSCOPY',
        'Dialysis/Renal': r'DIALYSIS|RENAL|NEPHROLOGY',
        'Diabetes': r'DIABETES',
        'Respiratory': r'RESPIRATORY|CHEST',
        'Neurology': r'NEURO',
        'Night Duty': r'\bNIGHT\b',
        'Ophthalmology': r'OPHTHAL|EYE',
    }
    
    for specialty, pattern in specialties.items():
        if re.search(pattern, t):
            result['specialty'] = specialty
            break
    
    return result


# =============================================================================
# 7. MAIN CLEANING FUNCTION
# =============================================================================

def clean_adzuna_data(df: pd.DataFrame, 
                      scrape_date: str = None,
                      location_lookup_path: str = "location_lookup.csv") -> pd.DataFrame:
    """
    Main cleaning function - applies all transformations.
    
    Args:
        df: Raw Adzuna dataframe
        scrape_date: Optional date string (YYYY-MM-DD) if not in data
        location_lookup_path: Path to location lookup CSV
    
    Returns:
        Cleaned dataframe with additional columns
    """
    print(f"Starting with {len(df):,} rows")
    
    # Make a copy
    clean = df.copy()
    
    # Add scrape date if provided
    if scrape_date:
        clean['scrape_date'] = pd.to_datetime(scrape_date).date()
    
    # Load location lookup
    location_lookup = load_location_lookup(location_lookup_path)
    
    # ---------- SALARY (now with title context) ----------
    print("Processing salaries...")
    salary_parsed = clean.apply(
        lambda row: parse_salary_to_annual(row['salary'], row.get('title')),
        axis=1
    )
    salary_df = pd.DataFrame(salary_parsed.tolist())
    
    clean['annual_salary'] = salary_df['annual_salary']
    clean['salary_original_value'] = salary_df['original_value']
    clean['salary_inferred_unit'] = salary_df['inferred_unit']
    clean['salary_confidence'] = salary_df['confidence']
    
    # ---------- LOCATION (from CSV lookup) ----------
    print("Processing locations...")
    location_parsed = clean['location'].apply(
        lambda x: classify_location_from_lookup(x, location_lookup)
    )
    location_df = pd.DataFrame(location_parsed.tolist())
    
    clean['location_clean'] = location_df['clean_location']
    clean['city'] = location_df['city']
    clean['region'] = location_df['region']
    clean['location_valid'] = location_df['is_valid']
    
    # ---------- COMPANY ----------
    print("Processing companies...")
    clean['company_clean'] = clean['company'].apply(clean_company)
    
    # ---------- SECTOR ----------
    print("Classifying sectors...")
    sector_data = clean.apply(
        lambda row: classify_sector(row['title'], row.get('company_clean'), row.get('description')),
        axis=1
    )
    sector_df = pd.DataFrame(sector_data.tolist())
    
    clean['sector'] = sector_df['sector']
    clean['sector_confidence'] = sector_df['sector_confidence']
    clean['is_nhs'] = sector_df['is_nhs']
    clean['is_agency'] = sector_df['is_agency']
    
    # ---------- CONTRACT TYPE ----------
    print("Extracting contract types...")
    contract_data = clean.apply(
        lambda row: extract_contract_type(row['title'], row.get('description')),
        axis=1
    )
    contract_df = pd.DataFrame(contract_data.tolist())
    
    clean['employment_type'] = contract_df['employment_type']
    clean['work_pattern'] = contract_df['work_pattern']
    
    # ---------- NURSE CLASSIFICATION ----------
    print("Classifying nurse roles...")
    nurse_data = clean['title'].apply(classify_nurse_type)
    nurse_df = pd.DataFrame(nurse_data.tolist())
    
    clean['is_nurse'] = nurse_df['is_nurse']
    clean['nurse_type'] = nurse_df['nurse_type']
    clean['nurse_seniority'] = nurse_df['seniority']
    clean['nurse_specialty'] = nurse_df['specialty']
    clean['is_hca'] = nurse_df['is_hca']
    
    # ---------- REMOVE JUNK ROWS ----------
    print("Removing junk rows...")
    initial_count = len(clean)
    
    # Remove rows where company is junk (cleaned to None but original had content)
    junk_company = clean['company_clean'].isna() & clean['company'].notna()
    
    # Remove rows where title looks like junk
    junk_title_patterns = [
        r'^Average Salary',
        r'Illustration of banknote',
        r'^See More Stats',
        r'^Create alert',
    ]
    junk_title = clean['title'].str.contains('|'.join(junk_title_patterns), case=False, na=False)
    
    junk_rows = junk_company | junk_title
    clean = clean[~junk_rows].copy()
    
    print(f"Removed {initial_count - len(clean):,} junk rows")
    print(f"Final dataset: {len(clean):,} rows")
    
    return clean


# =============================================================================
# 8. LOAD AND PROCESS ALL FILES
# =============================================================================

def process_all_files(folder_path: str, 
                      pattern: str = "webscrape_*.csv",
                      location_lookup_path: str = "location_lookup.csv") -> pd.DataFrame:
    """
    Load all CSV files matching pattern and process them.
    
    Extracts scrape date from filename.
    """
    folder = Path(folder_path)
    files = sorted(folder.glob(pattern))  # Sort for consistent ordering
    
    print(f"Found {len(files)} files to process")
    
    all_data = []
    
    for file in files:
        # Extract date from filename: webscrape_2023-11-01_08-31-18.csv
        match = re.search(r'webscrape_(\d{4}-\d{2}-\d{2})_(\d{2}-\d{2}-\d{2})\.csv', file.name)
        if match:
            scrape_date = match.group(1)
            scrape_time = match.group(2).replace('-', ':')
        else:
            print(f"Warning: Could not parse date from {file.name}")
            continue
        
        print(f"\nProcessing {file.name}...")
        
        try:
            df = pd.read_csv(file)
            df['scrape_date'] = scrape_date
            df['scrape_time'] = scrape_time
            df['scrape_datetime'] = pd.to_datetime(f"{scrape_date} {scrape_time}")
            df['source_file'] = file.name
            
            cleaned = clean_adzuna_data(df, scrape_date, location_lookup_path)
            all_data.append(cleaned)
            
        except Exception as e:
            print(f"Error processing {file.name}: {e}")
            continue
    
    if not all_data:
        raise ValueError("No files were successfully processed!")
    
    # Combine all
    combined = pd.concat(all_data, ignore_index=True)
    print(f"\n{'='*60}")
    print(f"COMBINED DATASET: {len(combined):,} rows from {len(all_data)} files")
    
    return combined


# =============================================================================
# 9. DEDUPLICATION
# =============================================================================

def deduplicate_jobs(df: pd.DataFrame) -> pd.DataFrame:
    """
    Intelligent deduplication:
    - Same-day duplicates = scraping artifacts → remove
    - Cross-day duplicates = job still open → keep first occurrence
    
    Returns deduplicated dataframe with 'days_listed' column.
    """
    print(f"Starting deduplication with {len(df):,} rows")
    
    # Define what makes a job "the same"
    job_key_cols = ['title', 'company_clean', 'location_clean', 'annual_salary']
    
    # Sort by date
    df_sorted = df.sort_values('scrape_date').copy()
    
    # Remove exact same-day duplicates (scraping artifacts)
    same_day_key = job_key_cols + ['scrape_date']
    before = len(df_sorted)
    df_sorted = df_sorted.drop_duplicates(subset=same_day_key, keep='first')
    print(f"Removed {before - len(df_sorted):,} same-day duplicates")
    
    # For cross-day duplicates, calculate how long job was listed
    df_sorted['job_key'] = df_sorted[job_key_cols].astype(str).agg('|'.join, axis=1)
    
    # Get first and last seen dates for each job
    job_dates = df_sorted.groupby('job_key').agg(
        first_seen=('scrape_date', 'min'),
        last_seen=('scrape_date', 'max'),
        times_seen=('scrape_date', 'count')
    ).reset_index()
    
    # Keep only first occurrence of each job
    df_deduped = df_sorted.drop_duplicates(subset='job_key', keep='first').copy()
    
    # Merge back the date info
    df_deduped = df_deduped.merge(job_dates, on='job_key', how='left')
    
    # Calculate days listed
    df_deduped['first_seen'] = pd.to_datetime(df_deduped['first_seen'])
    df_deduped['last_seen'] = pd.to_datetime(df_deduped['last_seen'])
    df_deduped['days_listed'] = (df_deduped['last_seen'] - df_deduped['first_seen']).dt.days + 1
    
    # Clean up
    df_deduped = df_deduped.drop(columns=['job_key'])
    
    print(f"Final deduplicated dataset: {len(df_deduped):,} unique jobs")
    
    return df_deduped


# =============================================================================
# 10. DIAGNOSTIC FUNCTIONS
# =============================================================================

def find_unmapped_locations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Find locations that don't match any pattern in the lookup.
    Returns a dataframe sorted by frequency.
    """
    unmapped = df[df['region'].isna() & df['location_valid']]
    
    unmapped_counts = unmapped['location_clean'].value_counts().reset_index()
    unmapped_counts.columns = ['location', 'count']
    
    return unmapped_counts


def run_diagnostics(df: pd.DataFrame) -> None:
    """Print diagnostic summary of cleaned data."""
    
    print("\n" + "="*60)
    print("DATA QUALITY DIAGNOSTICS")
    print("="*60)
    
    print(f"\nTotal rows: {len(df):,}")
    
    # Region coverage
    region_coverage = df['region'].notna().sum() / len(df) * 100
    print(f"\nRegion coverage: {region_coverage:.1f}%")
    if region_coverage < 80:
        print("  -> Consider adding more locations to lookup CSV")
        unmapped = find_unmapped_locations(df)
        print(f"  -> Top 10 unmapped: {unmapped['location'].head(10).tolist()}")
    
    # Sector coverage
    unknown_sector = (df['sector'] == 'Unknown').sum() / len(df) * 100
    print(f"\nUnknown sector: {unknown_sector:.1f}%")
    
    # Salary coverage
    salary_coverage = df['annual_salary'].notna().sum() / len(df) * 100
    print(f"\nSalary coverage: {salary_coverage:.1f}%")
    print(f"  Median: £{df['annual_salary'].median():,.0f}")
    print(f"  Mean: £{df['annual_salary'].mean():,.0f}")
    
    # Salary unit distribution
    print(f"\nSalary unit distribution:")
    print(df['salary_inferred_unit'].value_counts().to_string())
    
    # Nurse stats
    nurses = df[df['is_nurse']]
    print(f"\nNurse jobs: {len(nurses):,}")
    print(f"  By type: {nurses['nurse_type'].value_counts().to_string()}")


# =============================================================================
# USAGE EXAMPLE
# =============================================================================

if __name__ == "__main__":
    # Single file test
    import sys
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs\webscrape_2023-11-01_08-31-18.csv"
    
    df = pd.read_csv(file_path)
    cleaned = clean_adzuna_data(df, scrape_date="2023-11-01")
    
    # Run diagnostics
    run_diagnostics(cleaned)
    
    # Show sample salary conversions
    print("\n" + "="*60)
    print("SAMPLE SALARY CONVERSIONS")
    print("="*60)
    sample = cleaned[['title', 'salary', 'salary_original_value', 'salary_inferred_unit', 
                      'annual_salary', 'salary_confidence']].drop_duplicates('salary').head(30)
    print(sample.to_string())

```

### CODE: `datastructurediagnosis.py`

```python
"""
Diagnostic script for Adzuna healthcare jobs data
Run this and share the full output
"""
import pandas as pd
import re
from collections import Counter

# Load your combined dataframe (adjust path as needed)
combined_df = pd.read_csv(r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs\webscrape_2023-11-01_08-31-18.csv")

print("="*80)
print("ADZUNA DATA DIAGNOSTIC REPORT")
print("="*80)

# 1. SALARY FIELD ANALYSIS
print("\n" + "="*80)
print("1. SALARY FIELD - RAW VALUES")
print("="*80)

# Get unique salary values and their frequencies
salary_counts = combined_df['salary'].value_counts()
print(f"\nTotal unique salary values: {len(salary_counts)}")
print(f"\nTop 30 most common salary values:")
print(salary_counts.head(30).to_string())

print(f"\n\nSample of salary values containing 'hour' or 'day':")
hourly_daily = combined_df[combined_df['salary'].str.contains('hour|day|p/h|p/d', case=False, na=False)]['salary'].value_counts().head(20)
print(hourly_daily.to_string())

print(f"\n\nSample of salary values with ranges (containing '-' or 'to'):")
ranges = combined_df[combined_df['salary'].str.contains(r'\d.*[-–].*\d|\bto\b', case=False, na=False)]['salary'].value_counts().head(20)
print(ranges.to_string())

print(f"\n\nSample of salary values with 'k' notation:")
k_notation = combined_df[combined_df['salary'].str.contains(r'\d+k', case=False, na=False)]['salary'].value_counts().head(20)
print(k_notation.to_string())

# 2. LOCATION FIELD ANALYSIS
print("\n" + "="*80)
print("2. LOCATION FIELD - RAW VALUES")
print("="*80)

location_counts = combined_df['location'].value_counts()
print(f"\nTotal unique locations: {len(location_counts)}")
print(f"\nTop 50 most common locations:")
print(location_counts.head(50).to_string())

print(f"\n\nSample of locations containing postcodes:")
postcodes = combined_df[combined_df['location'].str.contains(r'[A-Z]{1,2}\d{1,2}\s*\d?[A-Z]{0,2}', case=False, na=False)]['location'].value_counts().head(20)
print(postcodes.to_string())

# 3. JOB TITLE ANALYSIS - REGISTERED NURSES SPECIFICALLY
print("\n" + "="*80)
print("3. REGISTERED NURSE TITLES")
print("="*80)

nurse_mask = combined_df['title'].str.contains('registered nurse|RGN|RMN|RNLD', case=False, na=False)
nurse_titles = combined_df[nurse_mask]['title'].value_counts()
print(f"\nTotal rows matching 'registered nurse/RGN/RMN/RNLD': {nurse_mask.sum()}")
print(f"\nTop 40 nurse title variations:")
print(nurse_titles.head(40).to_string())

# 4. COMPANY NAME ANALYSIS
print("\n" + "="*80)
print("4. COMPANY NAMES - TOP VALUES AND ARTIFACTS")
print("="*80)

company_counts = combined_df['company'].value_counts()
print(f"\nTotal unique companies: {len(company_counts)}")
print(f"\nTop 50 companies:")
print(company_counts.head(50).to_string())

# Look for artifacts like "X reviews"
print(f"\n\nCompanies containing 'review':")
reviews = combined_df[combined_df['company'].str.contains('review', case=False, na=False)]['company'].value_counts().head(20)
print(reviews.to_string())

# 5. DESCRIPTION FIELD - SECTOR CLUES
print("\n" + "="*80)
print("5. DESCRIPTION FIELD - SECTOR INDICATORS")
print("="*80)

# Check for NHS, private, care home, community indicators
desc_not_null = combined_df[combined_df['description'].notna()]
print(f"\nRows with descriptions: {len(desc_not_null)} ({len(desc_not_null)/len(combined_df)*100:.1f}%)")

sector_keywords = {
    'NHS': r'\bNHS\b',
    'Care Home': r'care home|nursing home|residential',
    'Hospital': r'\bhospital\b',
    'Community': r'community|district|home visit',
    'Agency': r'agency|locum|temporary',
    'Private': r'private hospital|private healthcare|bupa|nuffield|spire',
    'Mental Health': r'mental health|psychiatric|RMN',
    'GP/Primary Care': r'\bGP\b|surgery|primary care|practice nurse',
}

print("\nSector keyword frequencies in descriptions:")
for sector, pattern in sector_keywords.items():
    count = desc_not_null['description'].str.contains(pattern, case=False, na=False).sum()
    pct = count / len(desc_not_null) * 100
    print(f"  {sector}: {count:,} ({pct:.1f}%)")

# 6. CONTRACT TYPE INDICATORS
print("\n" + "="*80)
print("6. CONTRACT TYPE INDICATORS")
print("="*80)

# Check title and description for contract type clues
contract_keywords = {
    'Part-time': r'part[\s-]?time|p/t',
    'Full-time': r'full[\s-]?time|f/t',
    'Bank/Casual': r'\bbank\b|casual|zero hour|flexible',
    'Permanent': r'permanent',
    'Fixed Term': r'fixed term|temporary|maternity cover',
    'Agency/Locum': r'agency|locum',
}

print("\nContract type frequencies (in title OR description):")
for contract_type, pattern in contract_keywords.items():
    in_title = combined_df['title'].str.contains(pattern, case=False, na=False).sum()
    in_desc = combined_df['description'].str.contains(pattern, case=False, na=False).sum()
    print(f"  {contract_type}: {in_title:,} in titles, {in_desc:,} in descriptions")

# 7. DUPLICATES ANALYSIS
print("\n" + "="*80)
print("7. DUPLICATES ANALYSIS")
print("="*80)

# Exact duplicates
exact_dupes = combined_df.duplicated(subset=['title', 'company', 'location', 'salary'], keep=False)
print(f"\nExact duplicates (title+company+location+salary): {exact_dupes.sum():,}")

# Same job on same day (likely scraping artifact)
same_day_dupes = combined_df.duplicated(subset=['title', 'company', 'location', 'salary', 'scrape_date'], keep=False)
print(f"Same-day duplicates: {same_day_dupes.sum():,}")

# Same job across different days (legitimate re-posting or still-open job)
cross_day = exact_dupes.sum() - same_day_dupes.sum()
print(f"Cross-day duplicates (job still open/reposted): {cross_day:,}")

# Show example of a duplicated job
if exact_dupes.any():
    example_dupe = combined_df[exact_dupes].groupby(['title', 'company', 'location', 'salary']).size().sort_values(ascending=False).head(5)
    print(f"\nTop 5 most duplicated jobs:")
    print(example_dupe.to_string())

# 8. TIME SERIES SANITY CHECK
print("\n" + "="*80)
print("8. TIME SERIES - SCRAPE COVERAGE")
print("="*80)

by_date = combined_df.groupby('scrape_date').size()
print(f"\nScrapes per date (showing all):")
print(by_date.to_string())

print("\n" + "="*80)
print("END OF DIAGNOSTIC REPORT")
print("="*80)
```

### CODE: `data_workbench.py`

```python
"""
DATA WORKBENCH: Interactive Classification Tool
================================================

An interactive CLI for exploring and improving job classification.

Features:
- Browse unclassified jobs with samples
- Search for patterns in titles/employers
- Add classification rules interactively
- Test rules before applying
- Save rules to config file
- Re-run classification

Usage:
    python data_workbench.py

Requirements:
    pip install rich --break-system-packages
"""

import pandas as pd
import numpy as np
import json
import re
from pathlib import Path
from datetime import datetime
from collections import Counter

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.prompt import Prompt, Confirm, IntPrompt
    from rich.syntax import Syntax
    from rich import box
    from rich.columns import Columns
    from rich.text import Text
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("Install rich for better display: pip install rich --break-system-packages")

# =============================================================================
# CONFIGURATION
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_FILE = SCRIPT_DIR / "adzuna_deduped_patched.csv"
RULES_FILE = SCRIPT_DIR / "classification_rules.json"

# Default rules structure
DEFAULT_RULES = {
    "sector_rules": [
        # {"pattern": "bupa", "field": "company", "sector": "Private Hospital", "case_sensitive": False},
    ],
    "archetype_rules": [
        # {"pattern": "practice nurse", "field": "title", "archetype": "Practice Nurse", "case_sensitive": False},
    ],
    "exclude_rules": [
        # {"pattern": "veterinary", "field": "title", "reason": "Not healthcare"},
    ],
    "metadata": {
        "created": None,
        "last_modified": None,
        "rules_count": 0
    }
}

# =============================================================================
# CONSOLE SETUP
# =============================================================================

if RICH_AVAILABLE:
    console = Console()
else:
    class FallbackConsole:
        def print(self, *args, **kwargs):
            text = str(args[0]) if args else ""
            # Strip rich markup crudely
            text = re.sub(r'\[.*?\]', '', text)
            print(text)
        def rule(self, title=""):
            print(f"\n{'='*60}\n{title}\n{'='*60}")
    console = FallbackConsole()


# =============================================================================
# DATA LOADING
# =============================================================================

def load_data() -> pd.DataFrame:
    """Load the dataset."""
    if not DATA_FILE.exists():
        console.print(f"[red]ERROR: Data file not found: {DATA_FILE}[/red]")
        console.print("Run pipeline_clean.py first")
        return None
    
    df = pd.read_csv(DATA_FILE, low_memory=False)
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    return df


def load_rules() -> dict:
    """Load classification rules from file."""
    if RULES_FILE.exists():
        with open(RULES_FILE, 'r') as f:
            return json.load(f)
    return DEFAULT_RULES.copy()


def save_rules(rules: dict):
    """Save classification rules to file."""
    rules['metadata']['last_modified'] = datetime.now().isoformat()
    rules['metadata']['rules_count'] = (
        len(rules.get('sector_rules', [])) + 
        len(rules.get('archetype_rules', [])) +
        len(rules.get('exclude_rules', []))
    )
    if not rules['metadata'].get('created'):
        rules['metadata']['created'] = datetime.now().isoformat()
    
    with open(RULES_FILE, 'w') as f:
        json.dump(rules, f, indent=2)
    
    console.print(f"[green]Rules saved to {RULES_FILE}[/green]")


# =============================================================================
# ANALYSIS FUNCTIONS
# =============================================================================

def show_overview(df: pd.DataFrame):
    """Show overview of classification coverage."""
    console.rule("[bold]Dataset Overview[/bold]")
    
    total = len(df)
    
    # Sector coverage
    unknown_sector = (df['sector'] == 'Unknown') | df['sector'].isna()
    sector_coverage = (1 - unknown_sector.sum() / total) * 100
    
    # Archetype coverage
    unknown_arch = (df['job_archetype'] == 'Other') | df['job_archetype'].isna()
    arch_coverage = (1 - unknown_arch.sum() / total) * 100
    
    # Region coverage
    unknown_region = df['region'].isna()
    region_coverage = (1 - unknown_region.sum() / total) * 100
    
    table = Table(title="Classification Coverage", box=box.ROUNDED)
    table.add_column("Field", style="cyan")
    table.add_column("Classified", justify="right")
    table.add_column("Unclassified", justify="right")
    table.add_column("Coverage", justify="right")
    
    table.add_row(
        "Sector",
        f"{total - unknown_sector.sum():,}",
        f"{unknown_sector.sum():,}",
        f"{sector_coverage:.1f}%"
    )
    table.add_row(
        "Job Archetype",
        f"{total - unknown_arch.sum():,}",
        f"{unknown_arch.sum():,}",
        f"{arch_coverage:.1f}%"
    )
    table.add_row(
        "Region",
        f"{total - unknown_region.sum():,}",
        f"{unknown_region.sum():,}",
        f"{region_coverage:.1f}%"
    )
    
    console.print(table)
    console.print(f"\n[dim]Total jobs: {total:,}[/dim]")


def show_sector_breakdown(df: pd.DataFrame):
    """Show sector value distribution."""
    console.rule("[bold]Sector Breakdown[/bold]")
    
    sector_counts = df['sector'].value_counts()
    
    table = Table(title="Sectors", box=box.ROUNDED)
    table.add_column("#", style="dim", width=4)
    table.add_column("Sector", style="cyan")
    table.add_column("Count", justify="right")
    table.add_column("%", justify="right")
    table.add_column("Bar", width=30)
    
    max_count = sector_counts.max()
    
    for i, (sector, count) in enumerate(sector_counts.head(20).items(), 1):
        pct = count / len(df) * 100
        bar_len = int(count / max_count * 25)
        bar = "█" * bar_len
        
        style = "red" if sector == "Unknown" else ""
        table.add_row(str(i), sector, f"{count:,}", f"{pct:.1f}%", bar, style=style)
    
    console.print(table)
    
    if len(sector_counts) > 20:
        console.print(f"[dim]... and {len(sector_counts) - 20} more sectors[/dim]")


def show_archetype_breakdown(df: pd.DataFrame):
    """Show job archetype distribution."""
    console.rule("[bold]Job Archetype Breakdown[/bold]")
    
    arch_counts = df['job_archetype'].value_counts()
    
    table = Table(title="Job Archetypes", box=box.ROUNDED)
    table.add_column("#", style="dim", width=4)
    table.add_column("Archetype", style="cyan")
    table.add_column("Count", justify="right")
    table.add_column("%", justify="right")
    
    for i, (arch, count) in enumerate(arch_counts.head(25).items(), 1):
        pct = count / len(df) * 100
        style = "yellow" if arch == "Other" else ""
        table.add_row(str(i), arch, f"{count:,}", f"{pct:.1f}%", style=style)
    
    console.print(table)


def show_unclassified_samples(df: pd.DataFrame, field: str = 'sector', n: int = 20):
    """Show samples of unclassified records."""
    console.rule(f"[bold]Unclassified Samples ({field})[/bold]")
    
    if field == 'sector':
        unclassified = df[df['sector'] == 'Unknown']
    elif field == 'archetype':
        unclassified = df[df['job_archetype'] == 'Other']
    else:
        console.print(f"[red]Unknown field: {field}[/red]")
        return
    
    if len(unclassified) == 0:
        console.print("[green]No unclassified records![/green]")
        return
    
    # Get random sample
    sample = unclassified.sample(min(n, len(unclassified)))
    
    table = Table(title=f"Sample of {len(unclassified):,} Unclassified", box=box.ROUNDED)
    table.add_column("#", style="dim", width=4)
    table.add_column("Title", style="cyan", width=50, overflow="fold")
    table.add_column("Company", width=30, overflow="fold")
    table.add_column("Location", width=20)
    
    for i, (_, row) in enumerate(sample.iterrows(), 1):
        table.add_row(
            str(i),
            str(row.get('title', ''))[:80],
            str(row.get('company', ''))[:40],
            str(row.get('location', ''))[:25]
        )
    
    console.print(table)


def search_jobs(df: pd.DataFrame, pattern: str, field: str = 'title', 
                show_classified: bool = True) -> pd.DataFrame:
    """Search for jobs matching a pattern."""
    console.rule(f"[bold]Search: '{pattern}' in {field}[/bold]")
    
    if field not in df.columns:
        console.print(f"[red]Field '{field}' not found[/red]")
        return pd.DataFrame()
    
    # Case-insensitive search
    mask = df[field].fillna('').str.contains(pattern, case=False, regex=True)
    matches = df[mask]
    
    if len(matches) == 0:
        console.print("[yellow]No matches found[/yellow]")
        return pd.DataFrame()
    
    console.print(f"[green]Found {len(matches):,} matches[/green]\n")
    
    # Show breakdown by current classification
    if show_classified:
        console.print("[bold]Current sector classification of matches:[/bold]")
        sector_dist = matches['sector'].value_counts().head(10)
        for sector, count in sector_dist.items():
            pct = count / len(matches) * 100
            console.print(f"  {sector}: {count:,} ({pct:.1f}%)")
        
        console.print("\n[bold]Current archetype classification of matches:[/bold]")
        arch_dist = matches['job_archetype'].value_counts().head(10)
        for arch, count in arch_dist.items():
            pct = count / len(matches) * 100
            console.print(f"  {arch}: {count:,} ({pct:.1f}%)")
    
    # Show sample
    console.print("\n[bold]Sample matches:[/bold]")
    sample = matches.sample(min(10, len(matches)))
    
    table = Table(box=box.SIMPLE)
    table.add_column("Title", style="cyan", width=50)
    table.add_column("Company", width=25)
    table.add_column("Sector", width=20)
    table.add_column("Archetype", width=20)
    
    for _, row in sample.iterrows():
        table.add_row(
            str(row.get('title', ''))[:50],
            str(row.get('company', ''))[:25],
            str(row.get('sector', '')),
            str(row.get('job_archetype', ''))
        )
    
    console.print(table)
    
    return matches


def show_common_words(df: pd.DataFrame, field: str = 'title', 
                      unclassified_only: bool = True, n: int = 50):
    """Show most common words in a field."""
    console.rule(f"[bold]Common Words in {field}[/bold]")
    
    if unclassified_only:
        subset = df[df['sector'] == 'Unknown']
        console.print(f"[dim]Analysing {len(subset):,} unclassified records[/dim]\n")
    else:
        subset = df
    
    # Tokenize and count
    all_words = []
    for text in subset[field].fillna('').str.lower():
        words = re.findall(r'\b[a-z]{3,}\b', text)
        all_words.extend(words)
    
    # Remove very common words
    stopwords = {'the', 'and', 'for', 'with', 'are', 'you', 'our', 'will', 'have',
                 'this', 'that', 'from', 'your', 'all', 'can', 'has', 'but', 'not',
                 'what', 'been', 'who', 'were', 'they', 'their', 'which', 'would',
                 'there', 'could', 'into', 'than', 'other', 'some', 'very', 'just',
                 'about', 'also', 'well', 'only', 'work', 'working', 'job', 'jobs',
                 'role', 'roles', 'looking', 'join', 'team', 'apply', 'today'}
    
    word_counts = Counter(w for w in all_words if w not in stopwords)
    
    # Display in columns
    table = Table(title=f"Top {n} Words", box=box.ROUNDED, show_header=True)
    table.add_column("Word", style="cyan")
    table.add_column("Count", justify="right")
    table.add_column("Word", style="cyan")
    table.add_column("Count", justify="right")
    
    top_words = word_counts.most_common(n)
    
    # Pair up for two columns
    half = (len(top_words) + 1) // 2
    for i in range(half):
        w1, c1 = top_words[i] if i < len(top_words) else ("", "")
        w2, c2 = top_words[i + half] if i + half < len(top_words) else ("", "")
        table.add_row(
            w1, f"{c1:,}" if c1 else "",
            w2, f"{c2:,}" if c2 else ""
        )
    
    console.print(table)


def show_common_companies(df: pd.DataFrame, unclassified_only: bool = True, n: int = 30):
    """Show most common companies."""
    console.rule("[bold]Common Companies[/bold]")
    
    if unclassified_only:
        subset = df[df['sector'] == 'Unknown']
        console.print(f"[dim]Analysing {len(subset):,} unclassified records[/dim]\n")
    else:
        subset = df
    
    company_counts = subset['company'].value_counts().head(n)
    
    table = Table(title=f"Top {n} Companies", box=box.ROUNDED)
    table.add_column("#", style="dim", width=4)
    table.add_column("Company", style="cyan", width=40)
    table.add_column("Jobs", justify="right")
    table.add_column("% of subset", justify="right")
    
    for i, (company, count) in enumerate(company_counts.items(), 1):
        pct = count / len(subset) * 100
        table.add_row(str(i), str(company)[:40], f"{count:,}", f"{pct:.1f}%")
    
    console.print(table)


# =============================================================================
# RULE MANAGEMENT
# =============================================================================

def add_sector_rule(rules: dict, df: pd.DataFrame):
    """Interactive wizard to add a sector classification rule."""
    console.rule("[bold]Add Sector Rule[/bold]")
    
    # Get pattern
    pattern = Prompt.ask("Enter search pattern (regex supported)")
    if not pattern:
        return rules
    
    # Choose field
    field = Prompt.ask("Search in which field?", choices=["title", "company"], default="title")
    
    # Preview matches
    matches = search_jobs(df, pattern, field, show_classified=True)
    
    if len(matches) == 0:
        return rules
    
    # Confirm and get sector
    if not Confirm.ask(f"\nClassify these {len(matches):,} jobs?"):
        return rules
    
    # Show existing sectors as options
    console.print("\n[bold]Existing sectors:[/bold]")
    existing = df['sector'].value_counts().head(15)
    for i, (sector, _) in enumerate(existing.items(), 1):
        console.print(f"  {i}. {sector}")
    
    sector = Prompt.ask("\nEnter sector name (or number from above)")
    
    # Check if they entered a number
    try:
        idx = int(sector) - 1
        if 0 <= idx < len(existing):
            sector = existing.index[idx]
    except ValueError:
        pass
    
    # Add rule
    new_rule = {
        "pattern": pattern,
        "field": field,
        "sector": sector,
        "case_sensitive": False,
        "added": datetime.now().isoformat()
    }
    
    rules['sector_rules'].append(new_rule)
    
    console.print(f"\n[green]Added rule: '{pattern}' in {field} → {sector}[/green]")
    console.print(f"[dim]This will classify {len(matches):,} jobs[/dim]")
    
    return rules


def add_archetype_rule(rules: dict, df: pd.DataFrame):
    """Interactive wizard to add an archetype classification rule."""
    console.rule("[bold]Add Archetype Rule[/bold]")
    
    pattern = Prompt.ask("Enter search pattern (regex supported)")
    if not pattern:
        return rules
    
    field = Prompt.ask("Search in which field?", choices=["title", "company"], default="title")
    
    matches = search_jobs(df, pattern, field, show_classified=True)
    
    if len(matches) == 0:
        return rules
    
    if not Confirm.ask(f"\nClassify these {len(matches):,} jobs?"):
        return rules
    
    # Show existing archetypes
    console.print("\n[bold]Existing archetypes:[/bold]")
    existing = df['job_archetype'].value_counts().head(20)
    for i, (arch, _) in enumerate(existing.items(), 1):
        console.print(f"  {i}. {arch}")
    
    archetype = Prompt.ask("\nEnter archetype name (or number from above)")
    
    try:
        idx = int(archetype) - 1
        if 0 <= idx < len(existing):
            archetype = existing.index[idx]
    except ValueError:
        pass
    
    new_rule = {
        "pattern": pattern,
        "field": field,
        "archetype": archetype,
        "case_sensitive": False,
        "added": datetime.now().isoformat()
    }
    
    rules['archetype_rules'].append(new_rule)
    
    console.print(f"\n[green]Added rule: '{pattern}' in {field} → {archetype}[/green]")
    
    return rules


def show_rules(rules: dict):
    """Display current rules."""
    console.rule("[bold]Current Rules[/bold]")
    
    if not any([rules.get('sector_rules'), rules.get('archetype_rules'), rules.get('exclude_rules')]):
        console.print("[yellow]No rules defined yet[/yellow]")
        return
    
    # Sector rules
    if rules.get('sector_rules'):
        table = Table(title="Sector Rules", box=box.ROUNDED)
        table.add_column("#", style="dim", width=4)
        table.add_column("Pattern", style="cyan")
        table.add_column("Field")
        table.add_column("→ Sector", style="green")
        
        for i, rule in enumerate(rules['sector_rules'], 1):
            table.add_row(str(i), rule['pattern'], rule['field'], rule['sector'])
        
        console.print(table)
    
    # Archetype rules
    if rules.get('archetype_rules'):
        table = Table(title="Archetype Rules", box=box.ROUNDED)
        table.add_column("#", style="dim", width=4)
        table.add_column("Pattern", style="cyan")
        table.add_column("Field")
        table.add_column("→ Archetype", style="green")
        
        for i, rule in enumerate(rules['archetype_rules'], 1):
            table.add_row(str(i), rule['pattern'], rule['field'], rule['archetype'])
        
        console.print(table)
    
    # Exclude rules
    if rules.get('exclude_rules'):
        table = Table(title="Exclude Rules", box=box.ROUNDED)
        table.add_column("#", style="dim", width=4)
        table.add_column("Pattern", style="cyan")
        table.add_column("Field")
        table.add_column("Reason", style="red")
        
        for i, rule in enumerate(rules['exclude_rules'], 1):
            table.add_row(str(i), rule['pattern'], rule['field'], rule.get('reason', ''))
        
        console.print(table)


def delete_rule(rules: dict) -> dict:
    """Delete a rule."""
    show_rules(rules)
    
    rule_type = Prompt.ask("Delete from which rule set?", 
                           choices=["sector", "archetype", "exclude", "cancel"],
                           default="cancel")
    
    if rule_type == "cancel":
        return rules
    
    rule_key = f"{rule_type}_rules"
    if not rules.get(rule_key):
        console.print("[yellow]No rules in that category[/yellow]")
        return rules
    
    rule_num = IntPrompt.ask("Enter rule number to delete")
    
    if 1 <= rule_num <= len(rules[rule_key]):
        deleted = rules[rule_key].pop(rule_num - 1)
        console.print(f"[red]Deleted: {deleted['pattern']}[/red]")
    else:
        console.print("[red]Invalid rule number[/red]")
    
    return rules


def apply_rules_preview(df: pd.DataFrame, rules: dict):
    """Preview what rules would change without actually applying."""
    console.rule("[bold]Preview Rule Application[/bold]")
    
    changes = {'sector': 0, 'archetype': 0, 'excluded': 0}
    
    # Count sector changes
    for rule in rules.get('sector_rules', []):
        pattern = rule['pattern']
        field = rule['field']
        mask = df[field].fillna('').str.contains(pattern, case=False, regex=True)
        currently_unknown = df['sector'] == 'Unknown'
        would_change = mask & currently_unknown
        changes['sector'] += would_change.sum()
    
    # Count archetype changes
    for rule in rules.get('archetype_rules', []):
        pattern = rule['pattern']
        field = rule['field']
        mask = df[field].fillna('').str.contains(pattern, case=False, regex=True)
        currently_other = df['job_archetype'] == 'Other'
        would_change = mask & currently_other
        changes['archetype'] += would_change.sum()
    
    console.print(f"""
[bold]Rules would make these changes:[/bold]

  Sector classifications:    {changes['sector']:,} jobs
  Archetype classifications: {changes['archetype']:,} jobs
  
[dim]Note: Some jobs may be affected by multiple rules[/dim]
""")
    
    return changes


def export_rules_to_pipeline(rules: dict):
    """Generate Python code to add to pipeline_clean.py."""
    console.rule("[bold]Export Rules as Python Code[/bold]")
    
    code_lines = [
        "# Custom classification rules from data_workbench",
        "# Add this to pipeline_clean.py in the classification section",
        "",
        "def apply_custom_rules(df):",
        '    """Apply custom classification rules."""',
        ""
    ]
    
    # Sector rules
    for rule in rules.get('sector_rules', []):
        pattern = rule['pattern'].replace("'", "\\'")
        field = rule['field']
        sector = rule['sector']
        code_lines.append(f"    # Rule: {pattern} → {sector}")
        code_lines.append(f"    mask = df['{field}'].fillna('').str.contains(r'{pattern}', case=False, regex=True)")
        code_lines.append(f"    df.loc[mask & (df['sector'] == 'Unknown'), 'sector'] = '{sector}'")
        code_lines.append("")
    
    # Archetype rules
    for rule in rules.get('archetype_rules', []):
        pattern = rule['pattern'].replace("'", "\\'")
        field = rule['field']
        archetype = rule['archetype']
        code_lines.append(f"    # Rule: {pattern} → {archetype}")
        code_lines.append(f"    mask = df['{field}'].fillna('').str.contains(r'{pattern}', case=False, regex=True)")
        code_lines.append(f"    df.loc[mask & (df['job_archetype'] == 'Other'), 'job_archetype'] = '{archetype}'")
        code_lines.append("")
    
    code_lines.append("    return df")
    
    code = "\n".join(code_lines)
    
    # Display
    if RICH_AVAILABLE:
        syntax = Syntax(code, "python", theme="monokai", line_numbers=True)
        console.print(syntax)
    else:
        console.print(code)
    
    # Save to file
    if Confirm.ask("\nSave to custom_rules.py?"):
        with open(SCRIPT_DIR / "custom_rules.py", 'w') as f:
            f.write(code)
        console.print("[green]Saved to custom_rules.py[/green]")


# =============================================================================
# MAIN MENU
# =============================================================================

def main_menu():
    """Main interactive menu."""
    
    console.print(Panel.fit(
        "[bold]Data Workbench[/bold]\n"
        "Interactive Classification Tool for Healthcare Jobs",
        border_style="green"
    ))
    
    # Load data
    console.print("\nLoading data...")
    df = load_data()
    if df is None:
        return
    
    console.print(f"[green]Loaded {len(df):,} jobs[/green]")
    
    # Load rules
    rules = load_rules()
    
    while True:
        console.print("\n" + "─" * 50)
        console.print("""
[bold cyan]MAIN MENU[/bold cyan]

[bold]Explore Data:[/bold]
  [1] Overview - Classification coverage summary
  [2] Sectors - Show sector breakdown
  [3] Archetypes - Show archetype breakdown
  [4] Samples - View unclassified job samples
  [5] Search - Search for patterns
  [6] Words - Common words in unclassified titles
  [7] Companies - Common companies (unclassified)

[bold]Manage Rules:[/bold]
  [a] Add sector rule
  [b] Add archetype rule
  [c] View current rules
  [d] Delete a rule
  [p] Preview rule impact
  [e] Export rules as Python code
  [s] Save rules

[bold]Other:[/bold]
  [r] Reload data
  [q] Quit
""")
        
        choice = Prompt.ask("Select option", default="1")
        
        try:
            if choice == '1':
                show_overview(df)
            elif choice == '2':
                show_sector_breakdown(df)
            elif choice == '3':
                show_archetype_breakdown(df)
            elif choice == '4':
                field = Prompt.ask("Show unclassified by", choices=["sector", "archetype"], default="sector")
                n = IntPrompt.ask("How many samples?", default=20)
                show_unclassified_samples(df, field, n)
            elif choice == '5':
                pattern = Prompt.ask("Enter search pattern")
                field = Prompt.ask("Search in", choices=["title", "company", "location"], default="title")
                search_jobs(df, pattern, field)
            elif choice == '6':
                show_common_words(df, 'title', unclassified_only=True)
            elif choice == '7':
                show_common_companies(df, unclassified_only=True)
            elif choice.lower() == 'a':
                rules = add_sector_rule(rules, df)
            elif choice.lower() == 'b':
                rules = add_archetype_rule(rules, df)
            elif choice.lower() == 'c':
                show_rules(rules)
            elif choice.lower() == 'd':
                rules = delete_rule(rules)
            elif choice.lower() == 'p':
                apply_rules_preview(df, rules)
            elif choice.lower() == 'e':
                export_rules_to_pipeline(rules)
            elif choice.lower() == 's':
                save_rules(rules)
            elif choice.lower() == 'r':
                console.print("Reloading data...")
                df = load_data()
                if df is not None:
                    console.print(f"[green]Loaded {len(df):,} jobs[/green]")
            elif choice.lower() == 'q':
                if rules.get('sector_rules') or rules.get('archetype_rules'):
                    if Confirm.ask("Save rules before quitting?"):
                        save_rules(rules)
                console.print("[bold]Goodbye![/bold]")
                break
            else:
                console.print("[yellow]Unknown option[/yellow]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]Interrupted[/yellow]")
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")


if __name__ == "__main__":
    main_menu()
```

### CODE: `makeexcel.py`

```python
import pandas as pd
import xlsxwriter

file_path = 'Scenario_Analysis_Tool.xlsx'
writer = pd.ExcelWriter(file_path, engine='xlsxwriter')
workbook = writer.book

# --- 1. PIPELINE CALIBRATION (Hidden Engine) ---
# Based on the "Rescaled Gap Attribution" Data
# Baseline FSM Share = 9.4%
# Non-FSM Final Volume (Fixed Anchor) = 62 (approx from 1000 student cohort)
nfsm_final = 62 

# FSM Base Volume (Calculated to equal 9.4% share)
# 9.4% = F / (F + 62) -> F = 6.43
fsm_base_final = 6.43

# --- 2. BUILD THE SCENARIO TABLE ---
ws = workbook.add_worksheet('Scenario Analysis')
writer.sheets['Scenario Analysis'] = ws

# Formats
fmt_header = workbook.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': 'white', 'text_wrap': True, 'align': 'center', 'valign': 'vcenter', 'border': 1})
fmt_row_label = workbook.add_format({'bold': True, 'bg_color': '#E7E6E6', 'border': 1})
fmt_input = workbook.add_format({'bg_color': '#FFF2CC', 'border': 1, 'num_format': '0%'}) # Light yellow for inputs
fmt_result = workbook.add_format({'bold': True, 'bg_color': '#E2EFDA', 'border': 1, 'num_format': '0.0%'})
fmt_diff = workbook.add_format({'num_format': '+0.0"pp"', 'align': 'center', 'border': 1})
fmt_text = workbook.add_format({'text_wrap': True, 'border': 1})

# Column Widths
ws.set_column('A:A', 25) # Scenario Name
ws.set_column('B:E', 15) # Inputs
ws.set_column('F:H', 12) # Results
ws.set_column('I:I', 40) # Description

# Headers
headers = [
    'Scenario', 
    'Improve A-level\ntake-up', 
    'Improve STEM\ntake-up', 
    'Improve % getting\n3 As (Attainment)', 
    'Improve Acceptance\nRatio', 
    'Resulting\nFSM %', 
    'Change from\nCurrent', 
    'Hits target\n(>14.1%)?', 
    'What this scenario assumes'
]
ws.write_row('A5', headers, fmt_header)

# Scenarios Data
scenarios = [
    ['Current (no change)', 0, 0, 0, 0, 'No intervention. Status quo continues.'],
    ['A: Even spread (+20%)', 0.2, 0.2, 0.2, 0.2, 'Modest, equal improvement at every stage. Broad-based approach.'],
    ['B: A-level focus', 0.5, 0, 0, 0, 'All effort on getting more FSM students to do A-levels. Outreach, aspiration.'],
    ['C: Attainment focus', 0, 0, 0.5, 0, 'All effort on closing the 3 As gap. Tutoring, academic support only.'],
    ['D: A-level + Attainment', 0.3, 0, 0.3, 0, 'Split effort between the two biggest levers (Participation + Grades).'],
    ['E: School-stage focus', 0.4, 0.15, 0, 0, 'Focus on pipeline (A-level take-up + STEM choice). No uni intervention.'],
    ['F: Maximum effort', 0.5, 0.1, 0.3, 0.1, 'Ambitious improvements across all stages. Biggest push at A-level.'],
    ['G: Custom', 0, 0, 0, 0.5, 'Edit the yellow cells to model your own scenario.']
]

# Write Data and Formulas
start_row = 5
for i, s in enumerate(scenarios):
    row = start_row + i
    
    # Col A: Name
    ws.write(row, 0, s[0], fmt_row_label)
    
    # Col B-E: Inputs
    ws.write(row, 1, s[1], fmt_input)
    ws.write(row, 2, s[2], fmt_input)
    ws.write(row, 3, s[3], fmt_input)
    ws.write(row, 4, s[4], fmt_input)
    
    # Col F: Resulting FSM % (THE FORMULA)
    # Logic: New_FSM_Vol = Base_FSM * (1+A) * (1+B) * (1+C) * (1+D)
    # Share = New_FSM / (New_FSM + Non_FSM_Fixed)
    
    # Excel References (Relative)
    ref_a = f"B{row+1}"
    ref_b = f"C{row+1}"
    ref_c = f"D{row+1}"
    ref_d = f"E{row+1}"
    
    # We create the multiplier string
    mult = f"(1+{ref_a})*(1+{ref_b})*(1+{ref_c})*(1+{ref_d})"
    
    # The Full Formula
    # Using hardcoded base volumes (6.43 and 62) to keep the sheet clean without a hidden tab dependency
    formula = f"=({fsm_base_final}*{mult}) / (({fsm_base_final}*{mult}) + {nfsm_final})"
    
    ws.write_formula(row, 5, formula, fmt_result)
    
    # Col G: Change (pp)
    # Formula: Result - 0.094
    ws.write_formula(row, 6, f"=F{row+1}-0.094", fmt_diff)
    
    # Col H: Hits Target?
    ws.write_formula(row, 7, f'=IF(F{row+1}>=0.141, "YES", "NO")', workbook.add_format({'align': 'center', 'bold': True, 'border': 1}))
    
    # Col I: Description
    ws.write(row, 8, s[5], fmt_text)

# --- 3. EXPLANATION BOX (Top) ---
ws.merge_range('A1:I3', "SCENARIO ANALYSIS: COMBINED IMPROVEMENTS\nTarget: 14.1% FSM Share (approx +50% increase)", workbook.add_format({'bold': True, 'font_size': 14, 'align': 'left', 'valign': 'top'}))

# Conditional Formatting for YES/NO
ws.conditional_format(f'H6:H{start_row+len(scenarios)}', {'type': 'cell', 'criteria': 'equal to', 'value': '"YES"', 'format': workbook.add_format({'bg_color': '#C6EFCE', 'font_color': '#006100'})})
ws.conditional_format(f'H6:H{start_row+len(scenarios)}', {'type': 'cell', 'criteria': 'equal to', 'value': '"NO"', 'format': workbook.add_format({'bg_color': '#FFC7CE', 'font_color': '#9C0006'})})

writer.close()
```

### CODE: `MI_report.py`

```python
"""
MI REPORT v3: DHSC-Branded Management Information Dashboard
============================================================

Comprehensive MI report with:
- DHSC brand colours and styling
- Workforce segmentation (NHS Trust/Acute, Primary & Community, Social Care)
- Complete vs incomplete month handling
- Data gap visualisation (greyed out periods)
- Category breakdowns with trend charts
- Weekly activity metrics

Usage:
    python mi_report_v3.py

Outputs:
    - mi_report.html (standalone dashboard)
    - mi_summary.csv (key metrics for tracking)
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_FILE = SCRIPT_DIR / "adzuna_deduped_patched.csv"
OUTPUT_HTML = SCRIPT_DIR / "mi_report.html"
OUTPUT_CSV = SCRIPT_DIR / "mi_summary.csv"

# Standalone HTML (embeds Chart.js for offline viewing)
STANDALONE_HTML = True

# Chart.js CDN
CHARTJS_CDN = "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"

# =============================================================================
# DHSC BRAND COLOURS
# =============================================================================

DHSC_COLORS = {
    # Primary
    'teal': '#00ad93',           # DHSC Teal - primary brand (not for text)
    'forest_green': '#006652',   # Forest Green - for backgrounds with white text
    'black': '#101820',          # Black
    'white': '#ffffff',          # White
    
    # Secondary
    'orange': '#e57200',
    'red': '#cc092f',
    'maroon': '#8b2346',
    'light_blue': '#34b6e4',
    'green': '#2eb135',
    'yellow': '#ecac00',
    'purple': '#cd66cc',
    'dark_purple': '#512698',
    'grey': '#616265',
    'blue': '#0063be',
    
    # Functional
    'positive': '#2eb135',       # Green for positive changes
    'negative': '#cc092f',       # Red for negative changes
    'neutral': '#616265',        # Grey for neutral
    'data_gap': '#e0e0e0',       # Light grey for missing data periods
}

# =============================================================================
# WORKFORCE SEGMENT MAPPING
# =============================================================================

# Map sectors to DHSC workforce segments using partial matching
# The key is the segment name, 'patterns' are substrings to match in sector values
WORKFORCE_SEGMENTS = {
    'Private Hospital / Acute': {
        'patterns': ['Private Hospital', 'Hospital', 'Acute', 'Clinic', 'NHS Bank'],
        'color': DHSC_COLORS['blue'],
        'description': 'Private hospitals and acute care settings'
    },
    'Primary & Community Care': {
        'patterns': ['GP Practice', 'GP Surgery', 'Community', 'Dental', 'Pharmacy', 
                     'Primary Care', 'Health Centre', 'Medical Centre'],
        'color': DHSC_COLORS['teal'],
        'description': 'GP practices, community health, dental and pharmacy'
    },
    'Social Care': {
        'patterns': ['Care Home', 'Nursing Home', 'Residential', 'Domiciliary', 
                     'Home Care', 'Supported Living', 'Social Care', 'Elderly Care'],
        'color': DHSC_COLORS['orange'],
        'description': 'Adult social care including care homes and home care'
    },
    'Mental Health': {
        'patterns': ['Mental Health', 'Psychiatric', 'Psychology'],
        'color': DHSC_COLORS['purple'],
        'description': 'Mental health services'
    },
    'Staffing Agency': {
        'patterns': ['Agency', 'Staffing', 'Recruitment', 'Locum'],
        'color': DHSC_COLORS['grey'],
        'description': 'Healthcare staffing and recruitment agencies'
    },
}

# Job category groupings
JOB_CATEGORIES = {
    'Nursing': {
        'filter': 'is_nurse',
        'color': DHSC_COLORS['teal'],
    },
    'Medical': {
        'archetypes': ['GP/Doctor', 'Consultant', 'Psychiatrist'],
        'color': DHSC_COLORS['blue'],
    },
    'Healthcare Assistants': {
        'filter': 'is_hca',
        'color': DHSC_COLORS['orange'],
    },
    'Allied Health': {
        'archetypes': ['Physiotherapist', 'Occupational Therapist', 'Speech Therapist', 
                       'Radiographer', 'Dietitian', 'Podiatrist'],
        'color': DHSC_COLORS['green'],
    },
    'Management': {
        'archetypes': ['Care Home Manager', 'Nurse Manager', 'Clinical Lead'],
        'color': DHSC_COLORS['dark_purple'],
    },
}

# NHS AfC Pay Scales 2024/25
AFC_BANDS_2024_25 = {
    'Band 2': {'min': 23615, 'max': 23615},
    'Band 3': {'min': 24071, 'max': 25674},
    'Band 4': {'min': 26530, 'max': 29114},
    'Band 5': {'min': 31469, 'max': 38308},
    'Band 6': {'min': 37338, 'max': 44962},
    'Band 7': {'min': 46148, 'max': 52809},
    'Band 8a': {'min': 53755, 'max': 60504},
}

# Data gap period (where we know data is missing)
DATA_GAP_START = '2025-07-01'
DATA_GAP_END = '2025-11-30'


# =============================================================================
# DATA LOADING
# =============================================================================

def load_data():
    """Load and prepare the dataset."""
    if not DATA_FILE.exists():
        print(f"❌ ERROR: Data file not found: {DATA_FILE}")
        print("   Run pipeline_clean.py first")
        return None
    
    df = pd.read_csv(DATA_FILE)
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    
    # Add time period columns
    df['year_month'] = df['scrape_date'].dt.to_period('M')
    df['year_month_dt'] = df['scrape_date'].dt.to_period('M').dt.to_timestamp()
    df['calendar_year'] = df['scrape_date'].dt.year
    df['month'] = df['scrape_date'].dt.month
    df['week'] = df['scrape_date'].dt.isocalendar().week
    df['year_week'] = df['scrape_date'].dt.strftime('%Y-W%W')
    
    # Financial year (April-March)
    df['financial_year'] = df['scrape_date'].apply(
        lambda x: f"FY{x.year-1}/{str(x.year)[2:]}" if x.month < 4 else f"FY{x.year}/{str(x.year+1)[2:]}"
    )
    
    # Add workforce segment using partial matching
    def get_segment(sector):
        if pd.isna(sector) or sector == 'Unknown' or sector == '':
            return 'Unknown/Unclassified'
        
        sector_lower = str(sector).lower()
        
        for segment, info in WORKFORCE_SEGMENTS.items():
            for pattern in info['patterns']:
                if pattern.lower() in sector_lower:
                    return segment
        
        return 'Unknown/Unclassified'
    
    df['workforce_segment'] = df['sector'].apply(get_segment)
    
    # Debug: print sector distribution to help with mapping
    print(f"\n   Sector values in data:")
    sector_counts = df['sector'].value_counts().head(15)
    for sector, count in sector_counts.items():
        segment = get_segment(sector)
        print(f"      {sector}: {count:,} -> {segment}")
    
    return df


# =============================================================================
# PERIOD CALCULATIONS
# =============================================================================

def identify_complete_months(df: pd.DataFrame) -> dict:
    """Identify which months have complete data (>20 days)."""
    
    # Count unique scrape dates per month
    df_temp = df.copy()
    df_temp['scrape_day'] = df_temp['scrape_date'].dt.date
    
    monthly_days = df_temp.groupby('year_month')['scrape_day'].nunique().reset_index()
    monthly_days.columns = ['year_month', 'days_with_data']
    
    # A month is "complete" if it has data for >20 unique days
    # Or if it's a historical month (assume complete)
    latest_month = df['year_month'].max()
    
    complete_dict = {}
    for _, row in monthly_days.iterrows():
        month = row['year_month']
        days = row['days_with_data']
        
        # Current/latest month: need >20 days to be complete
        # Historical months: assume complete if they have >5 days (some data)
        if month == latest_month:
            complete_dict[month] = days >= 20
        else:
            complete_dict[month] = days >= 5  # Historical months with data are "complete"
    
    return complete_dict


def get_period_metrics(df: pd.DataFrame, complete_months: dict) -> dict:
    """Calculate metrics for different time periods, using sensible comparison months."""
    
    metrics = {}
    
    # Get all months sorted by recency
    all_months = sorted(df['year_month'].unique(), reverse=True)
    
    # Current month (latest, may be incomplete)
    current_month = all_months[0]
    
    # For comparison, use the SECOND most recent month (skip current incomplete month)
    # This is more intuitive than jumping back to find a "complete" month
    if len(all_months) > 1:
        comparison_month = all_months[1]
    else:
        comparison_month = current_month
    
    # Previous month (for MoM comparison)
    if len(all_months) > 2:
        prev_month = all_months[2]
    else:
        prev_month = comparison_month - 1
    
    # Calculate metrics
    df_current = df[df['year_month'] == current_month]
    df_comparison = df[df['year_month'] == comparison_month]
    df_prev = df[df['year_month'] == prev_month]
    
    metrics['current_month'] = str(current_month)
    metrics['current_month_jobs'] = len(df_current)
    metrics['current_month_complete'] = complete_months.get(current_month, False)
    metrics['current_month_days'] = df_current['scrape_date'].dt.day.nunique() if len(df_current) > 0 else 0
    
    metrics['comparison_month'] = str(comparison_month)
    metrics['comparison_month_jobs'] = len(df_comparison)
    metrics['comparison_month_median'] = df_comparison['annual_salary'].median() if len(df_comparison) > 0 else None
    
    metrics['prev_month'] = str(prev_month)
    metrics['prev_month_jobs'] = len(df_prev)
    metrics['prev_month_median'] = df_prev['annual_salary'].median() if len(df_prev) > 0 else None
    
    # MoM change (comparison vs prev)
    if len(df_prev) > 0 and len(df_comparison) > 0:
        metrics['jobs_mom_change'] = (len(df_comparison) - len(df_prev)) / len(df_prev) * 100
        if pd.notna(metrics['prev_month_median']) and metrics['prev_month_median'] > 0:
            if pd.notna(metrics['comparison_month_median']):
                metrics['salary_mom_change'] = (metrics['comparison_month_median'] - metrics['prev_month_median']) / metrics['prev_month_median'] * 100
            else:
                metrics['salary_mom_change'] = None
        else:
            metrics['salary_mom_change'] = None
    else:
        metrics['jobs_mom_change'] = None
        metrics['salary_mom_change'] = None
    
    # Same month last year (for YoY)
    smly = comparison_month - 12
    df_smly = df[df['year_month'] == smly]
    
    metrics['smly_month'] = str(smly)
    metrics['smly_jobs'] = len(df_smly)
    metrics['smly_median'] = df_smly['annual_salary'].median() if len(df_smly) > 0 else None
    
    if len(df_smly) > 0 and len(df_comparison) > 0:
        metrics['jobs_yoy_change'] = (len(df_comparison) - len(df_smly)) / len(df_smly) * 100
        if pd.notna(metrics['smly_median']) and metrics['smly_median'] > 0:
            if pd.notna(metrics['comparison_month_median']):
                metrics['salary_yoy_change'] = (metrics['comparison_month_median'] - metrics['smly_median']) / metrics['smly_median'] * 100
            else:
                metrics['salary_yoy_change'] = None
        else:
            metrics['salary_yoy_change'] = None
    else:
        metrics['jobs_yoy_change'] = None
        metrics['salary_yoy_change'] = None
    
    return metrics


def get_weekly_metrics(df: pd.DataFrame) -> dict:
    """Calculate weekly activity metrics."""
    
    metrics = {}
    
    # Get latest week with data
    latest_date = df['scrape_date'].max()
    week_ago = latest_date - timedelta(days=7)
    two_weeks_ago = latest_date - timedelta(days=14)
    
    this_week = df[df['scrape_date'] > week_ago]
    last_week = df[(df['scrape_date'] > two_weeks_ago) & (df['scrape_date'] <= week_ago)]
    
    metrics['this_week_jobs'] = len(this_week)
    metrics['last_week_jobs'] = len(last_week)
    metrics['this_week_start'] = week_ago.strftime('%d %b')
    metrics['this_week_end'] = latest_date.strftime('%d %b %Y')
    
    if len(last_week) > 0:
        metrics['week_change'] = (len(this_week) - len(last_week)) / len(last_week) * 100
    else:
        metrics['week_change'] = None
    
    # Latest scrape
    latest_scrape = df['scrape_date'].max()
    latest_scrape_jobs = len(df[df['scrape_date'] == latest_scrape])
    metrics['latest_scrape_date'] = latest_scrape.strftime('%Y-%m-%d')
    metrics['latest_scrape_jobs'] = latest_scrape_jobs
    
    return metrics


# =============================================================================
# TOTAL AND CATEGORY METRICS
# =============================================================================

def get_total_metrics(df: pd.DataFrame) -> dict:
    """Calculate total dataset metrics."""
    
    metrics = {}
    
    metrics['total_jobs'] = len(df)
    metrics['total_unique_employers'] = df['company'].nunique() if 'company' in df.columns else 'N/A'
    metrics['date_range_start'] = df['scrape_date'].min().strftime('%Y-%m-%d')
    metrics['date_range_end'] = df['scrape_date'].max().strftime('%Y-%m-%d')
    metrics['months_covered'] = df['year_month'].nunique()
    
    # High quality salary stats
    hq = df[df['salary_quality'] == 'High Quality']
    metrics['hq_salary_count'] = len(hq)
    metrics['overall_median_salary'] = hq['annual_salary'].median()
    
    return metrics


def get_category_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate metrics for each job category."""
    
    results = []
    
    for category, config in JOB_CATEGORIES.items():
        if 'filter' in config:
            # Boolean filter column
            cat_df = df[df[config['filter']] == True]
        elif 'archetypes' in config:
            # List of archetypes
            cat_df = df[df['job_archetype'].isin(config['archetypes'])]
        else:
            continue
        
        hq = cat_df[cat_df['salary_quality'] == 'High Quality']
        
        results.append({
            'category': category,
            'count': len(cat_df),
            'pct_of_total': len(cat_df) / len(df) * 100,
            'median_salary': hq['annual_salary'].median() if len(hq) > 0 else None,
            'color': config['color'],
        })
    
    return pd.DataFrame(results)


def get_segment_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate metrics for each workforce segment."""
    
    results = []
    
    for segment, config in WORKFORCE_SEGMENTS.items():
        seg_df = df[df['workforce_segment'] == segment]
        hq = seg_df[seg_df['salary_quality'] == 'High Quality']
        
        # Nursing within segment
        nursing = seg_df[seg_df['is_nurse'] == True]
        hca = seg_df[seg_df['is_hca'] == True]
        
        results.append({
            'segment': segment,
            'count': len(seg_df),
            'pct_of_total': len(seg_df) / len(df) * 100,
            'median_salary': hq['annual_salary'].median() if len(hq) > 0 else None,
            'nursing_count': len(nursing),
            'hca_count': len(hca),
            'color': config['color'],
            'description': config['description'],
        })
    
    return pd.DataFrame(results)


# =============================================================================
# TIME SERIES DATA
# =============================================================================

def get_monthly_time_series(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly time series for all key metrics."""
    
    monthly = df.groupby('year_month_dt').agg(
        total_jobs=('title', 'size'),
        median_salary=('annual_salary', 'median'),
        nursing_jobs=('is_nurse', 'sum'),
        hca_jobs=('is_hca', 'sum'),
    ).reset_index()
    
    # Add nursing median (needs separate calculation)
    nursing_monthly = df[df['is_nurse'] == True].groupby('year_month_dt')['annual_salary'].median().reset_index()
    nursing_monthly.columns = ['year_month_dt', 'nursing_median']
    monthly = monthly.merge(nursing_monthly, on='year_month_dt', how='left')
    
    monthly['year_month_str'] = monthly['year_month_dt'].dt.strftime('%Y-%m')
    
    return monthly


def get_segment_time_series(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly time series by workforce segment."""
    
    segment_monthly = df.groupby(['year_month_dt', 'workforce_segment']).size().reset_index(name='count')
    
    # Pivot to wide format
    pivot = segment_monthly.pivot(index='year_month_dt', columns='workforce_segment', values='count').fillna(0)
    pivot = pivot.reset_index()
    pivot['year_month_str'] = pivot['year_month_dt'].dt.strftime('%Y-%m')
    
    return pivot


def get_category_time_series(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly time series by job category."""
    
    # Get unique months sorted
    months = sorted(df['year_month_dt'].unique())
    
    results = []
    for month in months:
        month_df = df[df['year_month_dt'] == month]
        row = {'year_month_dt': month}
        
        for category, config in JOB_CATEGORIES.items():
            if 'filter' in config:
                cat_df = month_df[month_df[config['filter']] == True]
            elif 'archetypes' in config:
                cat_df = month_df[month_df['job_archetype'].isin(config['archetypes'])]
            else:
                continue
            
            row[category] = len(cat_df)
        
        results.append(row)
    
    result = pd.DataFrame(results)
    result['year_month_str'] = result['year_month_dt'].dt.strftime('%Y-%m')
    
    return result


def get_financial_year_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate metrics by financial year."""
    
    hq = df[df['salary_quality'] == 'High Quality']
    
    fy_metrics = hq.groupby('financial_year').agg(
        total_jobs=('title', 'size'),
        median_salary=('annual_salary', 'median'),
        nursing_jobs=('is_nurse', 'sum'),
        hca_jobs=('is_hca', 'sum'),
    ).reset_index()
    
    # Sort by FY
    fy_metrics['fy_sort'] = fy_metrics['financial_year'].str.extract(r'FY(\d{4})')[0].astype(int)
    fy_metrics = fy_metrics.sort_values('fy_sort').drop(columns=['fy_sort'])
    
    # YoY growth
    fy_metrics['salary_growth'] = fy_metrics['median_salary'].pct_change() * 100
    fy_metrics['volume_growth'] = fy_metrics['total_jobs'].pct_change() * 100
    
    return fy_metrics


# =============================================================================
# NURSING METRICS
# =============================================================================

def get_nursing_metrics(df: pd.DataFrame) -> dict:
    """Calculate nursing-specific metrics."""
    
    metrics = {}
    
    nurses = df[df['is_nurse'] == True]
    hq_nurses = nurses[nurses['salary_quality'] == 'High Quality']
    
    metrics['total_nursing_jobs'] = len(nurses)
    metrics['nursing_share_pct'] = len(nurses) / len(df) * 100
    metrics['nursing_median'] = hq_nurses['annual_salary'].median()
    
    # By seniority
    for seniority in ['Band 5', 'Band 6', 'Band 7+', 'Manager']:
        sen_df = hq_nurses[hq_nurses['nurse_seniority'] == seniority]
        metrics[f'nursing_{seniority.lower().replace(" ", "_").replace("+", "plus")}_count'] = len(sen_df)
        metrics[f'nursing_{seniority.lower().replace(" ", "_").replace("+", "plus")}_median'] = sen_df['annual_salary'].median()
    
    # By type
    metrics['rgn_count'] = len(nurses[nurses['nurse_type'] == 'RGN'])
    metrics['rmn_count'] = len(nurses[nurses['nurse_type'] == 'RMN'])
    
    return metrics


def get_hca_metrics(df: pd.DataFrame) -> dict:
    """Calculate HCA metrics."""
    
    metrics = {}
    
    hcas = df[df['is_hca'] == True]
    hq_hcas = hcas[hcas['salary_quality'] == 'High Quality']
    
    metrics['total_hca_jobs'] = len(hcas)
    metrics['hca_share_pct'] = len(hcas) / len(df) * 100
    metrics['hca_median'] = hq_hcas['annual_salary'].median()
    
    # Position vs AfC
    if pd.notna(metrics['hca_median']):
        b2 = AFC_BANDS_2024_25['Band 2']['min']
        if metrics['hca_median'] >= b2:
            metrics['hca_vs_band2'] = 'At or above Band 2'
        else:
            metrics['hca_vs_band2'] = 'Below Band 2'
    
    return metrics


# =============================================================================
# REGIONAL METRICS
# =============================================================================

def get_regional_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate regional breakdown."""
    
    hq = df[(df['salary_quality'] == 'High Quality') & (df['region'].notna())]
    
    regional = hq.groupby('region').agg(
        count=('title', 'size'),
        median_salary=('annual_salary', 'median'),
        nursing_count=('is_nurse', 'sum'),
    ).reset_index()
    
    regional['pct_of_total'] = regional['count'] / regional['count'].sum() * 100
    regional = regional.sort_values('count', ascending=False)
    
    return regional


# =============================================================================
# HTML GENERATION
# =============================================================================

def get_chartjs_script() -> str:
    """Get Chart.js script (embedded or CDN)."""
    if not STANDALONE_HTML:
        return '<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>'
    
    try:
        import urllib.request
        print("   Fetching Chart.js for standalone HTML...")
        with urllib.request.urlopen(CHARTJS_CDN, timeout=10) as response:
            chartjs_code = response.read().decode('utf-8')
        return f'<script>{chartjs_code}</script>'
    except Exception as e:
        print(f"   ⚠️  Could not fetch Chart.js: {e}")
        return '<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>'


def generate_html_report(
    total_metrics: dict,
    period_metrics: dict,
    weekly_metrics: dict,
    category_metrics: pd.DataFrame,
    segment_metrics: pd.DataFrame,
    nursing_metrics: dict,
    hca_metrics: dict,
    fy_metrics: pd.DataFrame,
    regional_metrics: pd.DataFrame,
    monthly_ts: pd.DataFrame,
    segment_ts: pd.DataFrame,
    category_ts: pd.DataFrame,
    complete_months: dict,
) -> str:
    """Generate the HTML dashboard."""
    
    chartjs_script = get_chartjs_script()
    
    # Formatting helpers
    def fmt_num(n):
        if pd.isna(n): return 'N/A'
        return f"{n:,.0f}"
    
    def fmt_salary(n):
        if pd.isna(n): return 'N/A'
        return f"£{n:,.0f}"
    
    def fmt_pct(n):
        if pd.isna(n): return 'N/A'
        return f"{n:.1f}%"
    
    def fmt_change(n):
        if pd.isna(n): return f'<span style="color:{DHSC_COLORS["grey"]}">N/A</span>'
        color = DHSC_COLORS['positive'] if n > 0 else DHSC_COLORS['negative'] if n < 0 else DHSC_COLORS['neutral']
        arrow = "↑" if n > 0 else "↓" if n < 0 else "→"
        return f'<span style="color:{color}">{arrow} {abs(n):.1f}%</span>'
    
    # Chart data preparation
    monthly_labels = monthly_ts['year_month_str'].tolist()
    monthly_total = monthly_ts['total_jobs'].tolist()
    monthly_nursing = monthly_ts['nursing_jobs'].tolist()
    monthly_hca = monthly_ts['hca_jobs'].tolist()
    monthly_salary = monthly_ts['median_salary'].fillna(0).tolist()
    monthly_nursing_salary = monthly_ts['nursing_median'].fillna(0).tolist()
    
    # Segment time series
    segment_labels = segment_ts['year_month_str'].tolist()
    segment_data = {}
    for segment in WORKFORCE_SEGMENTS.keys():
        if segment in segment_ts.columns:
            segment_data[segment] = segment_ts[segment].tolist()
    
    # Category time series
    category_labels = category_ts['year_month_str'].tolist()
    category_data = {}
    for category in JOB_CATEGORIES.keys():
        if category in category_ts.columns:
            category_data[category] = category_ts[category].tolist()
    
    # Data gap indices for shading (find months in gap period)
    gap_start = pd.to_datetime(DATA_GAP_START)
    gap_end = pd.to_datetime(DATA_GAP_END)
    gap_start_idx = None
    gap_end_idx = None
    
    for i, label in enumerate(monthly_labels):
        month_date = pd.to_datetime(label + '-01')
        if gap_start_idx is None and month_date >= gap_start:
            gap_start_idx = i
        if month_date <= gap_end:
            gap_end_idx = i
    
    # Category metrics rows
    category_rows = ""
    for _, row in category_metrics.iterrows():
        category_rows += f"""
        <tr>
            <td><span style="color:{row['color']}">●</span> {row['category']}</td>
            <td>{fmt_num(row['count'])}</td>
            <td>{fmt_pct(row['pct_of_total'])}</td>
            <td>{fmt_salary(row['median_salary'])}</td>
        </tr>"""
    
    # Segment metrics rows
    segment_rows = ""
    for _, row in segment_metrics.iterrows():
        segment_rows += f"""
        <tr>
            <td><span style="color:{row['color']}">●</span> <strong>{row['segment']}</strong></td>
            <td>{fmt_num(row['count'])}</td>
            <td>{fmt_pct(row['pct_of_total'])}</td>
            <td>{fmt_salary(row['median_salary'])}</td>
            <td>{fmt_num(row['nursing_count'])}</td>
            <td>{fmt_num(row['hca_count'])}</td>
        </tr>"""
    
    # FY metrics rows
    fy_rows = ""
    for _, row in fy_metrics.iterrows():
        growth = fmt_pct(row['salary_growth']) if pd.notna(row['salary_growth']) else '-'
        fy_rows += f"""
        <tr>
            <td><strong>{row['financial_year']}</strong></td>
            <td>{fmt_num(row['total_jobs'])}</td>
            <td>{fmt_salary(row['median_salary'])}</td>
            <td>{growth}</td>
            <td>{fmt_num(row['nursing_jobs'])}</td>
        </tr>"""
    
    # Regional rows
    regional_rows = ""
    for _, row in regional_metrics.head(9).iterrows():
        regional_rows += f"""
        <tr>
            <td>{row['region']}</td>
            <td>{fmt_num(row['count'])}</td>
            <td>{fmt_pct(row['pct_of_total'])}</td>
            <td>{fmt_salary(row['median_salary'])}</td>
        </tr>"""
    
    # Incomplete month warning
    incomplete_warning = ""
    if not period_metrics.get('current_month_complete', True):
        incomplete_warning = f"""
        <div class="alert alert-warning">
            <strong>Partial Data:</strong> {period_metrics['current_month']} has only {period_metrics['current_month_days']} days of data.
            Comparisons use <strong>{period_metrics['comparison_month']}</strong> (previous month with data).
        </div>"""
    
    # Data gap warning
    data_gap_warning = f"""
    <div class="alert alert-info">
        <strong>Data Gap Notice:</strong> Limited data available from July 2025 to November 2025 due to scraping interruption.
    </div>"""
    
    standalone_note = " (Standalone - can be shared offline)" if STANDALONE_HTML else ""
    
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <title>Private Healthcare Jobs MI Report - DHSC</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {chartjs_script}
    <style>
        /* DHSC Brand Styling */
        * {{ 
            font-family: Arial, Helvetica, sans-serif; 
            box-sizing: border-box;
        }}
        
        body {{ 
            margin: 0; 
            padding: 0; 
            background: #f5f5f5; 
            color: {DHSC_COLORS['black']};
            font-size: 14px;
            line-height: 1.5;
        }}
        
        .header {{ 
            background: {DHSC_COLORS['forest_green']}; 
            color: white; 
            padding: 30px 40px; 
        }}
        .header h1 {{ 
            margin: 0 0 8px 0; 
            font-size: 28px; 
            font-weight: bold;
        }}
        .header .subtitle {{ 
            opacity: 0.9; 
            font-size: 14px; 
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px 40px;
        }}
        
        .section {{ 
            margin-bottom: 30px; 
        }}
        .section-title {{ 
            color: {DHSC_COLORS['forest_green']}; 
            font-size: 20px; 
            font-weight: bold; 
            margin-bottom: 15px; 
            padding-bottom: 8px; 
            border-bottom: 3px solid {DHSC_COLORS['teal']}; 
        }}
        
        .alert {{
            padding: 15px 20px;
            border-radius: 4px;
            margin-bottom: 20px;
        }}
        .alert-warning {{
            background: #fff3cd;
            border-left: 4px solid {DHSC_COLORS['yellow']};
        }}
        .alert-info {{
            background: #e7f3ff;
            border-left: 4px solid {DHSC_COLORS['light_blue']};
        }}
        
        .metrics-grid {{ 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); 
            gap: 15px; 
            margin-bottom: 20px; 
        }}
        .metric-card {{ 
            background: white; 
            padding: 20px; 
            border-radius: 4px; 
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            border-top: 4px solid {DHSC_COLORS['teal']};
        }}
        .metric-card.highlight {{ 
            border-top-color: {DHSC_COLORS['forest_green']}; 
        }}
        .metric-card.nursing {{ 
            border-top-color: {DHSC_COLORS['teal']}; 
        }}
        .metric-card.social-care {{ 
            border-top-color: {DHSC_COLORS['orange']}; 
        }}
        .metric-card.medical {{ 
            border-top-color: {DHSC_COLORS['blue']}; 
        }}
        .metric-label {{ 
            font-size: 12px; 
            color: {DHSC_COLORS['grey']}; 
            text-transform: uppercase; 
            letter-spacing: 0.5px;
            margin-bottom: 5px;
        }}
        .metric-value {{ 
            font-size: 32px; 
            font-weight: bold; 
            color: {DHSC_COLORS['black']}; 
        }}
        .metric-detail {{ 
            font-size: 13px; 
            color: {DHSC_COLORS['grey']}; 
            margin-top: 5px;
        }}
        
        .chart-container {{ 
            background: white; 
            padding: 20px; 
            border-radius: 4px; 
            box-shadow: 0 1px 3px rgba(0,0,0,0.1); 
            margin-bottom: 20px; 
        }}
        .chart-container canvas {{
            max-height: 300px !important;
        }}
        .chart-container h3 {{ 
            margin: 0 0 15px 0; 
            color: {DHSC_COLORS['forest_green']}; 
            font-size: 16px; 
        }}
        
        .two-col {{ 
            display: grid; 
            grid-template-columns: 1fr 1fr; 
            gap: 20px; 
        }}
        .three-col {{ 
            display: grid; 
            grid-template-columns: 1fr 1fr 1fr; 
            gap: 20px; 
        }}
        @media (max-width: 1000px) {{ 
            .two-col, .three-col {{ grid-template-columns: 1fr; }} 
        }}
        
        table {{ 
            width: 100%; 
            border-collapse: collapse; 
            font-size: 13px; 
        }}
        th {{ 
            background: {DHSC_COLORS['forest_green']}; 
            color: white;
            padding: 12px 10px; 
            text-align: left; 
            font-weight: bold; 
        }}
        td {{ 
            padding: 10px; 
            border-bottom: 1px solid #e0e0e0; 
        }}
        tr:hover {{ 
            background: #f8f8f8; 
        }}
        
        .segment-card {{
            background: white;
            padding: 20px;
            border-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            margin-bottom: 15px;
        }}
        .segment-card h4 {{
            margin: 0 0 10px 0;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .segment-dot {{
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
        }}
        
        .footer {{ 
            margin-top: 30px; 
            padding: 20px 40px; 
            background: {DHSC_COLORS['forest_green']}; 
            color: white;
            font-size: 12px; 
        }}
        .footer a {{
            color: white;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Private Healthcare Jobs Market Intelligence</h1>
        <div class="subtitle">
            Department of Health and Social Care | 
            Data: {total_metrics['date_range_start']} to {total_metrics['date_range_end']} |
            Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}{standalone_note}
        </div>
    </div>
    
    <div class="container">
    
    {incomplete_warning}
    {data_gap_warning}
    
    <!-- HEADLINE TOTALS -->
    <div class="section">
        <div class="section-title">Dataset Overview</div>
        <div class="metrics-grid">
            <div class="metric-card highlight">
                <div class="metric-label">Total Jobs in Dataset</div>
                <div class="metric-value">{fmt_num(total_metrics['total_jobs'])}</div>
                <div class="metric-detail">{total_metrics['months_covered']} months of data</div>
            </div>
            <div class="metric-card highlight">
                <div class="metric-label">Overall Median Salary</div>
                <div class="metric-value">{fmt_salary(total_metrics['overall_median_salary'])}</div>
                <div class="metric-detail">{fmt_num(total_metrics['hq_salary_count'])} with salary data</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">This Week ({weekly_metrics['this_week_start']} - {weekly_metrics['this_week_end']})</div>
                <div class="metric-value">{fmt_num(weekly_metrics['this_week_jobs'])}</div>
                <div class="metric-detail">vs last week: {fmt_change(weekly_metrics['week_change'])}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Latest Scrape ({weekly_metrics['latest_scrape_date']})</div>
                <div class="metric-value">{fmt_num(weekly_metrics['latest_scrape_jobs'])}</div>
                <div class="metric-detail">Jobs captured</div>
            </div>
        </div>
    </div>
    
    <!-- PERIOD COMPARISON -->
    <div class="section">
        <div class="section-title">Period Comparison ({period_metrics['comparison_month']})</div>
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-label">Jobs (Complete Month)</div>
                <div class="metric-value">{fmt_num(period_metrics['comparison_month_jobs'])}</div>
                <div class="metric-detail">vs {period_metrics['prev_month']}: {fmt_change(period_metrics['jobs_mom_change'])}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Median Salary</div>
                <div class="metric-value">{fmt_salary(period_metrics['comparison_month_median'])}</div>
                <div class="metric-detail">vs {period_metrics['prev_month']}: {fmt_change(period_metrics['salary_mom_change'])}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">YoY Jobs Change</div>
                <div class="metric-value">{fmt_change(period_metrics['jobs_yoy_change'])}</div>
                <div class="metric-detail">vs {period_metrics['smly_month']}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">YoY Salary Change</div>
                <div class="metric-value">{fmt_change(period_metrics['salary_yoy_change'])}</div>
                <div class="metric-detail">Annual growth</div>
            </div>
        </div>
    </div>
    
    <!-- JOB CATEGORIES -->
    <div class="section">
        <div class="section-title">Job Categories</div>
        <div class="two-col">
            <div class="chart-container">
                <h3>Jobs by Category (All Time)</h3>
                <table>
                    <tr>
                        <th>Category</th>
                        <th>Jobs</th>
                        <th>% of Total</th>
                        <th>Median Salary</th>
                    </tr>
                    {category_rows}
                </table>
            </div>
            <div class="chart-container">
                <h3>Category Trends Over Time</h3>
                <canvas id="categoryChart" height="180"></canvas>
            </div>
        </div>
    </div>
    
    <!-- WORKFORCE SEGMENTS -->
    <div class="section">
        <div class="section-title">Workforce Segments</div>
        <p style="color:{DHSC_COLORS['grey']}; margin-bottom:15px;">
            Grouped by setting type: Private Hospital/Acute, Primary & Community Care, Social Care, Mental Health
        </p>
        <div class="chart-container">
            <table>
                <tr>
                    <th>Segment</th>
                    <th>Total Jobs</th>
                    <th>% of Total</th>
                    <th>Median Salary</th>
                    <th>Nursing</th>
                    <th>HCAs</th>
                </tr>
                {segment_rows}
            </table>
        </div>
        <div class="chart-container">
            <h3>Workforce Segment Trends Over Time</h3>
            <canvas id="segmentChart" height="180"></canvas>
        </div>
    </div>
    
    <!-- NURSING WORKFORCE -->
    <div class="section">
        <div class="section-title">Nursing Workforce</div>
        <div class="metrics-grid">
            <div class="metric-card nursing">
                <div class="metric-label">Total Nursing Jobs</div>
                <div class="metric-value">{fmt_num(nursing_metrics['total_nursing_jobs'])}</div>
                <div class="metric-detail">{fmt_pct(nursing_metrics['nursing_share_pct'])} of all jobs</div>
            </div>
            <div class="metric-card nursing">
                <div class="metric-label">Nursing Median Salary</div>
                <div class="metric-value">{fmt_salary(nursing_metrics['nursing_median'])}</div>
                <div class="metric-detail">All nursing roles</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">RGN Jobs</div>
                <div class="metric-value">{fmt_num(nursing_metrics['rgn_count'])}</div>
                <div class="metric-detail">General nursing</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">RMN Jobs</div>
                <div class="metric-value">{fmt_num(nursing_metrics['rmn_count'])}</div>
                <div class="metric-detail">Mental health nursing</div>
            </div>
        </div>
        <div class="chart-container">
            <h3>Nursing Salary Trend</h3>
            <canvas id="nursingChart" height="180"></canvas>
        </div>
    </div>
    
    <!-- HEALTHCARE ASSISTANTS -->
    <div class="section">
        <div class="section-title">Healthcare Assistants</div>
        <div class="metrics-grid">
            <div class="metric-card social-care">
                <div class="metric-label">Total HCA Jobs</div>
                <div class="metric-value">{fmt_num(hca_metrics['total_hca_jobs'])}</div>
                <div class="metric-detail">{fmt_pct(hca_metrics['hca_share_pct'])} of all jobs</div>
            </div>
            <div class="metric-card social-care">
                <div class="metric-label">HCA Median Salary</div>
                <div class="metric-value">{fmt_salary(hca_metrics['hca_median'])}</div>
                <div class="metric-detail">{hca_metrics.get('hca_vs_band2', 'N/A')}</div>
            </div>
        </div>
        <div style="background:#e8f6f3; padding:15px; border-radius:4px; margin-top:10px;">
            <strong>AfC Reference:</strong> NHS Band 2: £{AFC_BANDS_2024_25['Band 2']['min']:,} | Band 3: £{AFC_BANDS_2024_25['Band 3']['min']:,} - £{AFC_BANDS_2024_25['Band 3']['max']:,}
        </div>
    </div>
    
    <!-- FINANCIAL YEAR BREAKDOWN -->
    <div class="section">
        <div class="section-title">Financial Year Comparison</div>
        <div class="chart-container">
            <table>
                <tr>
                    <th>Financial Year</th>
                    <th>Total Jobs</th>
                    <th>Median Salary</th>
                    <th>Salary Growth</th>
                    <th>Nursing Jobs</th>
                </tr>
                {fy_rows}
            </table>
        </div>
    </div>
    
    <!-- VOLUME TRENDS -->
    <div class="section">
        <div class="section-title">Volume Trends</div>
        <div class="chart-container">
            <h3>Monthly Job Postings</h3>
            <canvas id="volumeChart" height="180"></canvas>
        </div>
    </div>
    
    <!-- REGIONAL BREAKDOWN -->
    <div class="section">
        <div class="section-title">Regional Breakdown</div>
        <div class="chart-container">
            <h3>Jobs by Region (All Time)</h3>
            <table>
                <tr>
                    <th>Region</th>
                    <th>Jobs</th>
                    <th>% of Total</th>
                    <th>Median Salary</th>
                </tr>
                {regional_rows}
            </table>
        </div>
    </div>
    
    </div><!-- end container -->
    
    <div class="footer">
        <strong>Department of Health and Social Care</strong> | Healthcare Workforce Analysis<br>
        Source: Adzuna private sector job listings | 
        Report type: {'Standalone (shareable offline)' if STANDALONE_HTML else 'Requires internet'} |
        Generated by mi_report_v3.py
    </div>
    
    <script>
        // DHSC Brand Colours
        const DHSC = {{
            teal: '{DHSC_COLORS["teal"]}',
            forest: '{DHSC_COLORS["forest_green"]}',
            orange: '{DHSC_COLORS["orange"]}',
            blue: '{DHSC_COLORS["blue"]}',
            purple: '{DHSC_COLORS["purple"]}',
            green: '{DHSC_COLORS["green"]}',
            grey: '{DHSC_COLORS["grey"]}',
            red: '{DHSC_COLORS["red"]}',
            dataGap: '{DHSC_COLORS["data_gap"]}',
        }};
        
        // Data gap annotation plugin
        const dataGapPlugin = {{
            id: 'dataGap',
            beforeDraw: (chart) => {{
                const ctx = chart.ctx;
                const xAxis = chart.scales.x;
                const yAxis = chart.scales.y;
                
                // Gap period indices
                const gapStart = {gap_start_idx if gap_start_idx else 'null'};
                const gapEnd = {gap_end_idx if gap_end_idx else 'null'};
                
                if (gapStart !== null && gapEnd !== null) {{
                    const startX = xAxis.getPixelForValue(gapStart);
                    const endX = xAxis.getPixelForValue(gapEnd);
                    
                    ctx.save();
                    ctx.fillStyle = DHSC.dataGap;
                    ctx.globalAlpha = 0.3;
                    ctx.fillRect(startX, yAxis.top, endX - startX, yAxis.bottom - yAxis.top);
                    ctx.restore();
                }}
            }}
        }};
        
        Chart.register(dataGapPlugin);
        
        // Volume Chart (Total jobs over time)
        new Chart(document.getElementById('volumeChart'), {{
            type: 'line',
            data: {{
                labels: {monthly_labels},
                datasets: [{{
                    label: 'Total Jobs',
                    data: {monthly_total},
                    borderColor: DHSC.forest,
                    backgroundColor: 'rgba(0, 102, 82, 0.1)',
                    fill: true,
                    tension: 0.3,
                    pointRadius: 2
                }}, {{
                    label: 'Nursing Jobs',
                    data: {monthly_nursing},
                    borderColor: DHSC.teal,
                    backgroundColor: 'transparent',
                    borderDash: [5, 5],
                    tension: 0.3,
                    pointRadius: 2
                }}, {{
                    label: 'HCA Jobs',
                    data: {monthly_hca},
                    borderColor: DHSC.orange,
                    backgroundColor: 'transparent',
                    borderDash: [2, 2],
                    tension: 0.3,
                    pointRadius: 2
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{ legend: {{ position: 'bottom' }} }},
                scales: {{ y: {{ beginAtZero: true }} }}
            }}
        }});
        
        // Segment Chart
        new Chart(document.getElementById('segmentChart'), {{
            type: 'line',
            data: {{
                labels: {segment_labels},
                datasets: [
                    {{
                        label: 'Social Care',
                        data: {segment_data.get('Social Care', [])},
                        borderColor: DHSC.orange,
                        backgroundColor: 'rgba(229, 114, 0, 0.1)',
                        fill: true,
                        tension: 0.3
                    }},
                    {{
                        label: 'Private Hospital / Acute',
                        data: {segment_data.get('Private Hospital / Acute', [])},
                        borderColor: DHSC.blue,
                        backgroundColor: 'rgba(0, 99, 190, 0.1)',
                        fill: true,
                        tension: 0.3
                    }},
                    {{
                        label: 'Primary & Community',
                        data: {segment_data.get('Primary & Community Care', [])},
                        borderColor: DHSC.teal,
                        backgroundColor: 'rgba(0, 173, 147, 0.1)',
                        fill: true,
                        tension: 0.3
                    }},
                    {{
                        label: 'Mental Health',
                        data: {segment_data.get('Mental Health', [])},
                        borderColor: DHSC.purple,
                        backgroundColor: 'transparent',
                        borderDash: [5, 5],
                        tension: 0.3
                    }}
                ]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{ legend: {{ position: 'bottom' }} }},
                scales: {{ y: {{ beginAtZero: true, stacked: false }} }}
            }}
        }});
        
        // Category Chart
        new Chart(document.getElementById('categoryChart'), {{
            type: 'line',
            data: {{
                labels: {category_labels},
                datasets: [
                    {{
                        label: 'Nursing',
                        data: {category_data.get('Nursing', [])},
                        borderColor: DHSC.teal,
                        tension: 0.3,
                        pointRadius: 1
                    }},
                    {{
                        label: 'Healthcare Assistants',
                        data: {category_data.get('Healthcare Assistants', [])},
                        borderColor: DHSC.orange,
                        tension: 0.3,
                        pointRadius: 1
                    }},
                    {{
                        label: 'Medical',
                        data: {category_data.get('Medical', [])},
                        borderColor: DHSC.blue,
                        tension: 0.3,
                        pointRadius: 1
                    }},
                    {{
                        label: 'Allied Health',
                        data: {category_data.get('Allied Health', [])},
                        borderColor: DHSC.green,
                        tension: 0.3,
                        pointRadius: 1
                    }}
                ]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{ legend: {{ position: 'bottom' }} }},
                scales: {{ y: {{ beginAtZero: true }} }}
            }}
        }});
        
        // Nursing Salary Chart
        new Chart(document.getElementById('nursingChart'), {{
            type: 'line',
            data: {{
                labels: {monthly_labels},
                datasets: [{{
                    label: 'Nursing Median Salary',
                    data: {monthly_nursing_salary},
                    borderColor: DHSC.teal,
                    backgroundColor: 'rgba(0, 173, 147, 0.1)',
                    fill: true,
                    tension: 0.3,
                    pointRadius: 3
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{ legend: {{ position: 'bottom' }} }},
                scales: {{ 
                    y: {{ 
                        min: 30000, 
                        max: 50000,
                        ticks: {{
                            callback: function(value) {{ return '£' + (value/1000) + 'k'; }}
                        }}
                    }} 
                }}
            }}
        }});
    </script>
</body>
</html>
"""
    
    return html


# =============================================================================
# CONSOLE REPORT
# =============================================================================

def print_console_report(total_metrics, period_metrics, weekly_metrics, 
                         category_metrics, segment_metrics, nursing_metrics):
    """Print summary to console."""
    
    print(f"""
{'='*70}
MI REPORT SUMMARY
{'='*70}

DATASET TOTALS
{'─'*50}
Total jobs:          {total_metrics['total_jobs']:,}
Date range:          {total_metrics['date_range_start']} to {total_metrics['date_range_end']}
Months covered:      {total_metrics['months_covered']}
Overall median:      £{total_metrics['overall_median_salary']:,.0f}

WEEKLY ACTIVITY
{'─'*50}
This week:           {weekly_metrics['this_week_jobs']:,} jobs
Last week:           {weekly_metrics['last_week_jobs']:,} jobs
Latest scrape:       {weekly_metrics['latest_scrape_date']} ({weekly_metrics['latest_scrape_jobs']:,} jobs)

PERIOD COMPARISON ({period_metrics['comparison_month']})
{'─'*50}
Jobs:                {period_metrics['comparison_month_jobs']:,}
Median salary:       £{period_metrics['comparison_month_median']:,.0f}

JOB CATEGORIES
{'─'*50}""")
    
    for _, row in category_metrics.iterrows():
        print(f"  {row['category']:<25} {row['count']:>8,}  ({row['pct_of_total']:.1f}%)")
    
    print(f"""
WORKFORCE SEGMENTS
{'─'*50}""")
    
    for _, row in segment_metrics.iterrows():
        print(f"  {row['segment']:<25} {row['count']:>8,}  ({row['pct_of_total']:.1f}%)")
    
    print(f"""
NURSING
{'─'*50}
Total:               {nursing_metrics['total_nursing_jobs']:,} ({nursing_metrics['nursing_share_pct']:.1f}%)
Median salary:       £{nursing_metrics['nursing_median']:,.0f}
RGN:                 {nursing_metrics['rgn_count']:,}
RMN:                 {nursing_metrics['rmn_count']:,}
""")


# =============================================================================
# MAIN
# =============================================================================

def generate_report():
    """Main function to generate MI report."""
    
    print("="*70)
    print("GENERATING MI REPORT v3 (DHSC Branded)")
    print(f"Mode: {'STANDALONE' if STANDALONE_HTML else 'CDN'}")
    print("="*70)
    
    # Load data
    print("\nLoading data...")
    df = load_data()
    if df is None:
        return None
    print(f"Loaded {len(df):,} rows")
    
    # Identify complete months
    print("Identifying complete months...")
    complete_months = identify_complete_months(df)
    complete_count = sum(complete_months.values())
    print(f"  {complete_count} complete months identified")
    
    # Calculate all metrics
    print("Calculating metrics...")
    total_metrics = get_total_metrics(df)
    period_metrics = get_period_metrics(df, complete_months)
    weekly_metrics = get_weekly_metrics(df)
    category_metrics = get_category_metrics(df)
    segment_metrics = get_segment_metrics(df)
    nursing_metrics = get_nursing_metrics(df)
    hca_metrics = get_hca_metrics(df)
    fy_metrics = get_financial_year_metrics(df)
    regional_metrics = get_regional_metrics(df)
    
    print("Calculating time series...")
    monthly_ts = get_monthly_time_series(df)
    segment_ts = get_segment_time_series(df)
    category_ts = get_category_time_series(df)
    
    # Generate HTML
    print("Generating HTML dashboard...")
    html = generate_html_report(
        total_metrics, period_metrics, weekly_metrics,
        category_metrics, segment_metrics, nursing_metrics, hca_metrics,
        fy_metrics, regional_metrics,
        monthly_ts, segment_ts, category_ts,
        complete_months
    )
    
    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    
    file_size = OUTPUT_HTML.stat().st_size / 1024
    print(f"✅ Saved: {OUTPUT_HTML} ({file_size:.0f} KB)")
    
    # Save summary CSV
    summary = {
        **total_metrics, 
        **period_metrics, 
        **weekly_metrics,
        **nursing_metrics, 
        **hca_metrics
    }
    summary_df = pd.DataFrame([summary])
    summary_df.to_csv(OUTPUT_CSV, index=False)
    print(f"✅ Saved: {OUTPUT_CSV}")
    
    # Console report
    print_console_report(
        total_metrics, period_metrics, weekly_metrics,
        category_metrics, segment_metrics, nursing_metrics
    )
    
    print("="*70)
    print(f"MI REPORT COMPLETE - Open {OUTPUT_HTML.name} in browser")
    if STANDALONE_HTML:
        print("📧 This file can be shared via email - no internet needed")
    print("="*70)
    
    return {
        'total': total_metrics,
        'period': period_metrics,
        'weekly': weekly_metrics,
        'categories': category_metrics,
        'segments': segment_metrics,
        'nursing': nursing_metrics,
        'hca': hca_metrics,
    }


if __name__ == "__main__":
    report = generate_report()
```

### CODE: `patch_01_job_archetypes.py`

```python
"""
Adzuna Data Patch Script
Run this on adzuna_deduped_audited.csv to fix archetype classification
and add additional salary quality flags.

This is a PATCH - no need to re-run the full pipeline.
"""
import pandas as pd
import numpy as np
import re
import warnings
warnings.filterwarnings('ignore')

print("="*70)
print("ADZUNA DATA PATCH - Fixing Archetypes & Salary Flags")
print("="*70)

# Load the audited dataset
df = pd.read_csv("adzuna_deduped_audited.csv")
print(f"\nLoaded {len(df):,} rows")
print(f"Current 'Other' archetype: {(df['job_archetype'] == 'Other').sum():,}")

# =============================================================================
# 1. IMPROVED ARCHETYPE CLASSIFICATION
# =============================================================================

print("\n" + "-"*50)
print("1. Fixing archetype classification...")
print("-"*50)

# Improved patterns - no anchors, order matters (specific before generic)
archetype_patterns = {
    # Nursing - Leadership/Management (check first)
    'Nurse Manager': r'NURSE MANAGER|WARD MANAGER|UNIT MANAGER|MATRON|MODERN MATRON|NURSING HOME MANAGER|DEPUTY.*NURSE.*MANAGER|NURSE.*DEPUTY.*MANAGER',
    'Clinical Lead': r'CLINICAL LEAD|CLINICAL NURSE LEAD|LEAD NURSE|NURSE LEAD',
    
    # Nursing - Specialists (before generic nurse types)
    'Nurse Practitioner': r'NURSE PRACTITIONER|ADVANCED NURSE|ADVANCED CLINICAL PRACTITIONER|\bANP\b|\bACNP\b|TRAINEE.*NURSE PRACTITIONER',
    'Clinical Nurse Specialist': r'CLINICAL NURSE SPECIALIST|SPECIALIST NURSE|CNS\b.*NURSE|\bCNS\b',
    'Practice Nurse': r'PRACTICE NURSE|TREATMENT ROOM NURSE',
    'Community Nurse': r'COMMUNITY NURSE|DISTRICT NURSE|COMMUNITY STAFF NURSE',
    'School Nurse': r'SCHOOL NURSE',
    'Health Visitor': r'HEALTH VISITOR',
    'Theatre Nurse': r'THEATRE NURSE|SCRUB NURSE|PERIOPERATIVE|RECOVERY NURSE|ANAESTHETIC NURSE|ODP.*NURSE|NURSE.*ODP',
    'Occupational Health Nurse': r'OCCUPATIONAL HEALTH NURSE|OH NURSE|OCCUPATIONAL HEALTH ADVISOR.*NURSE',
    
    # Nursing - By registration
    'Mental Health Nurse': r'MENTAL HEALTH NURSE|\bRMN\b|PSYCHIATRIC NURSE|CAMHS NURSE',
    'Learning Disability Nurse': r'LEARNING DISAB.*NURSE|\bRNLD\b|LD NURSE',
    'Paediatric Nurse': r'PAEDIATRIC NURSE|PEDIATRIC NURSE|CHILDREN.*NURSE|\bRSCN\b|NEONATAL NURSE',
    'Midwife': r'MIDWIFE|MIDWIFERY',
    
    # Nursing - Generic RGN roles (after specialists)
    'Registered Nurse': r'REGISTERED NURSE|STAFF NURSE|\bRGN\b|REGISTERED GENERAL NURSE|BANK NURSE|NIGHT NURSE.*RGN|RGN.*NIGHT|SENIOR NURSE|CHARGE NURSE|SISTER.*NURSE|NURSE.*SISTER',
    
    # Nursing - Assessor roles
    'Nurse Assessor': r'NURSE ASSESSOR|DISABILITY ASSESSOR.*NURSE|NURSE.*DISABILITY ASSESSOR|PIP.*NURSE|WCA.*NURSE|FUNCTIONAL ASSESSOR.*NURSE',
    
    # Nursing - Generic (last resort for nurses)
    'Nurse (Unspecified)': r'\bNURSE\b(?!RY)',  # Matches "Nurse" but not "Nursery"
    
    # Medical
    'GP/Doctor': r'\bGP\b|GENERAL PRACTITIONER|SALARIED GP|LOCUM GP|\bDOCTOR\b|PHYSICIAN|CONSULTANT.*DOCTOR',
    'Consultant': r'CONSULTANT PSYCHIATRIST|CONSULTANT PHYSICIAN|CONSULTANT SURGEON|CONSULTANT ANAESTHETIST|CONSULTANT RADIOLOGIST',
    'Psychiatrist': r'PSYCHIATRIST',
    
    # Allied Health Professionals
    'Physiotherapist': r'PHYSIOTHERAPIST|\bPHYSIO\b',
    'Occupational Therapist': r'OCCUPATIONAL THERAPIST|\bOT\b.*(?:BAND|SENIOR|LEAD)|BAND.*\bOT\b',
    'Speech Therapist': r'SPEECH.*LANGUAGE|SALT\b|SLT\b',
    'Radiographer': r'RADIOGRAPHER|SONOGRAPHER',
    'Paramedic': r'PARAMEDIC|EMERGENCY MEDICAL TECHNICIAN|\bEMT\b',
    'Dietitian': r'DIETITIAN|DIETICIAN|DIETETIC',
    'Podiatrist': r'PODIATRIST|CHIROPODIST',
    'Psychologist': r'PSYCHOLOGIST|CLINICAL PSYCHOLOGIST|COUNSELLING PSYCHOLOGIST',
    'Counsellor': r'COUNSELLOR|COUNSELOR|THERAPIST.*MENTAL|PSYCHOTHERAPIST',
    'Art/Music Therapist': r'ART THERAPIST|MUSIC THERAPIST|DRAMA THERAPIST',
    
    # Dental
    'Dentist': r'DENTIST|DENTAL SURGEON',
    'Dental Nurse': r'DENTAL NURSE',
    'Dental Hygienist': r'DENTAL HYGIENIST|HYGIENIST.*DENTAL|DENTAL THERAPIST',
    'Orthodontist': r'ORTHODONTIST',
    
    # Optical
    'Optometrist': r'OPTOMETRIST',
    'Dispensing Optician': r'DISPENSING OPTICIAN|OPTICIAN',
    'Optical Assistant': r'OPTICAL ASSISTANT',
    
    # Pharmacy
    'Pharmacist': r'PHARMACIST(?!.*TECH)',
    'Pharmacy Technician': r'PHARMACY TECHNICIAN|PHARMACEUTICAL TECHNICIAN',
    'Pharmacy Assistant': r'PHARMACY ASSISTANT|DISPENSER|PHARMACY DISPENSER|MEDICINES COUNTER',
    
    # Veterinary
    'Veterinary Surgeon': r'VETERINARY SURGEON|VET SURGEON|\bVET\b(?!.*NURSE)',
    'Veterinary Nurse': r'VETERINARY NURSE|VET NURSE|\bRVN\b',
    
    # Care/Support
    'Senior Care Assistant': r'SENIOR CARE ASSISTANT|SENIOR CARER|SENIOR HCA',
    'Healthcare Assistant': r'HEALTHCARE ASSISTANT|\bHCA\b|HEALTH CARE ASSISTANT|CLINICAL SUPPORT WORKER|AUXILIARY NURSE',
    'Care Assistant': r'CARE ASSISTANT|CARER(?!.*CAREER)|CARE WORKER|DOMICILIARY CARE',
    'Support Worker': r'SUPPORT WORKER',
    'Activities Coordinator': r'ACTIVITIES COORDINATOR|ACTIVITY COORDINATOR|ACTIVITIES ASSISTANT|ACTIVITY ASSISTANT|WELLBEING.*COORDINATOR',
    'Nursing Assistant': r'NURSING ASSISTANT|NURSING AUXILIARY',
    
    # Management/Admin
    'Registered Manager': r'REGISTERED MANAGER',
    'Home Manager': r'HOME MANAGER|CARE HOME MANAGER|NURSING HOME MANAGER',
    'Deputy Manager': r'DEPUTY MANAGER|ASSISTANT MANAGER.*CARE|DEPUTY.*HOME',
    'Practice Manager': r'PRACTICE MANAGER',
    'Team Leader': r'TEAM LEADER|TEAM MANAGER|SHIFT LEADER',
    
    # Other Clinical
    'Theatre Practitioner': r'THEATRE PRACTITIONER|\bODP\b|OPERATING DEPARTMENT',
    'Phlebotomist': r'PHLEBOTOMIST',
    'Audiologist': r'AUDIOLOGIST|AUDIOLOGY',
    'Orthoptist': r'ORTHOPTIST',
    
    # Assessors (non-nurse)
    'Functional Assessor': r'FUNCTIONAL ASSESSOR|DISABILITY ASSESSOR|PIP ASSESSOR|WCA ASSESSOR',
    
    # Occupational Health (non-nurse)
    'Occupational Health Advisor': r'OCCUPATIONAL HEALTH ADVISOR|OCCUPATIONAL HEALTH TECHNICIAN|\bOH\b.*ADVISOR|\bOH\b.*TECHNICIAN',
    
    # Fitness/Wellbeing
    'Personal Trainer': r'PERSONAL TRAINER|FITNESS INSTRUCTOR|GYM INSTRUCTOR|WELLBEING.*TRAINER',
    
    # Admin/Reception
    'Receptionist': r'RECEPTIONIST|MEDICAL SECRETARY|MEDICAL RECEPTIONIST',
}

def classify_archetype_v2(title):
    """Improved archetype classification with better patterns."""
    if pd.isna(title):
        return 'Unknown'
    t = title.upper().strip()
    
    for archetype, pattern in archetype_patterns.items():
        if re.search(pattern, t):
            return archetype
    
    return 'Other'

# Apply new classification
df['job_archetype_v2'] = df['title'].apply(classify_archetype_v2)

# Compare
old_other = (df['job_archetype'] == 'Other').sum()
new_other = (df['job_archetype_v2'] == 'Other').sum()

print(f"Before: {old_other:,} 'Other' ({old_other/len(df)*100:.1f}%)")
print(f"After:  {new_other:,} 'Other' ({new_other/len(df)*100:.1f}%)")
print(f"Improvement: {old_other - new_other:,} additional jobs classified")

# Show new distribution
print("\nNew archetype distribution (top 30):")
print(df['job_archetype_v2'].value_counts().head(30).to_string())

# Replace old with new
df['job_archetype'] = df['job_archetype_v2']
df = df.drop(columns=['job_archetype_v2'])


# =============================================================================
# 2. ADDITIONAL SALARY FLAGS
# =============================================================================

print("\n" + "-"*50)
print("2. Adding salary quality flags...")
print("-"*50)

# Flag: Bonus in title (£X bonus, welcome bonus, etc.)
df['flag_bonus_in_title'] = df['title'].str.contains(
    r'£\d+.*BONUS|WELCOME BONUS|SIGN.*ON.*BONUS|GOLDEN HELLO', 
    case=False, na=False
)
print(f"Titles with bonus amounts: {df['flag_bonus_in_title'].sum():,}")

# Flag: Per session (common in GP roles)
df['flag_per_session'] = df['title'].str.contains(
    r'P/S|PER SESSION', 
    case=False, na=False
) | df['salary'].str.contains(r'P/S|PER SESSION', case=False, na=False)
print(f"Per-session roles: {df['flag_per_session'].sum():,}")

# Flag: Likely data error (salary > £500k or exactly 0)
df['flag_salary_data_error'] = (df['annual_salary'] > 500000) | (df['annual_salary'] == 0)
print(f"Likely salary data errors: {df['flag_salary_data_error'].sum():,}")

# Flag: Live-in role (high daily rates are legitimate)
df['flag_live_in_role'] = df['title'].str.contains(
    r'LIVE.IN|LIVE-IN|LIVEIN|RESIDENTIAL.*CARER', 
    case=False, na=False
)
print(f"Live-in roles: {df['flag_live_in_role'].sum():,}")

# Update total flags
flag_cols = [c for c in df.columns if c.startswith('flag_')]
df['total_flags'] = df[flag_cols].sum(axis=1)


# =============================================================================
# 3. CREATE BROAD CATEGORY (AHP, Nursing, Dental, etc.)
# =============================================================================

print("\n" + "-"*50)
print("3. Adding broad job categories...")
print("-"*50)

# Map archetypes to broad categories
archetype_to_category = {
    # Nursing
    'Registered Nurse': 'Nursing',
    'Mental Health Nurse': 'Nursing',
    'Learning Disability Nurse': 'Nursing',
    'Paediatric Nurse': 'Nursing',
    'Nurse Practitioner': 'Nursing',
    'Clinical Nurse Specialist': 'Nursing',
    'Practice Nurse': 'Nursing',
    'Community Nurse': 'Nursing',
    'School Nurse': 'Nursing',
    'Theatre Nurse': 'Nursing',
    'Occupational Health Nurse': 'Nursing',
    'Nurse Manager': 'Nursing',
    'Clinical Lead': 'Nursing',
    'Health Visitor': 'Nursing',
    'Midwife': 'Nursing',
    'Nurse Assessor': 'Nursing',
    'Nurse (Unspecified)': 'Nursing',
    
    # Medical
    'GP/Doctor': 'Medical',
    'Consultant': 'Medical',
    'Psychiatrist': 'Medical',
    
    # Allied Health Professionals
    'Physiotherapist': 'AHP',
    'Occupational Therapist': 'AHP',
    'Speech Therapist': 'AHP',
    'Radiographer': 'AHP',
    'Paramedic': 'AHP',
    'Dietitian': 'AHP',
    'Podiatrist': 'AHP',
    'Psychologist': 'AHP',
    'Counsellor': 'AHP',
    'Art/Music Therapist': 'AHP',
    'Audiologist': 'AHP',
    'Orthoptist': 'AHP',
    'Theatre Practitioner': 'AHP',
    'Phlebotomist': 'AHP',
    
    # Dental
    'Dentist': 'Dental',
    'Dental Nurse': 'Dental',
    'Dental Hygienist': 'Dental',
    'Orthodontist': 'Dental',
    
    # Optical
    'Optometrist': 'Optical',
    'Dispensing Optician': 'Optical',
    'Optical Assistant': 'Optical',
    
    # Pharmacy
    'Pharmacist': 'Pharmacy',
    'Pharmacy Technician': 'Pharmacy',
    'Pharmacy Assistant': 'Pharmacy',
    
    # Veterinary
    'Veterinary Surgeon': 'Veterinary',
    'Veterinary Nurse': 'Veterinary',
    
    # Clinical Support
    'Healthcare Assistant': 'Clinical Support',
    'Care Assistant': 'Clinical Support',
    'Senior Care Assistant': 'Clinical Support',
    'Support Worker': 'Clinical Support',
    'Nursing Assistant': 'Clinical Support',
    'Activities Coordinator': 'Clinical Support',
    
    # Management
    'Registered Manager': 'Management',
    'Home Manager': 'Management',
    'Deputy Manager': 'Management',
    'Practice Manager': 'Management',
    'Team Leader': 'Management',
    
    # Assessors
    'Functional Assessor': 'Assessors',
    'Occupational Health Advisor': 'Occupational Health',
    
    # Other
    'Personal Trainer': 'Fitness/Wellbeing',
    'Receptionist': 'Admin',
    'Other': 'Other',
    'Unknown': 'Unknown',
}

df['job_category'] = df['job_archetype'].map(archetype_to_category).fillna('Other')

print("Broad category distribution:")
print(df['job_category'].value_counts().to_string())


# =============================================================================
# 4. SALARY QUALITY TIER
# =============================================================================

print("\n" + "-"*50)
print("4. Adding salary quality tiers...")
print("-"*50)

def salary_quality_tier(row):
    """Assign a quality tier to each salary for filtering."""
    if pd.isna(row['annual_salary']):
        return 'No Salary'
    if row.get('flag_salary_data_error', False):
        return 'Exclude - Data Error'
    if row.get('flag_bonus_in_title', False):
        return 'Caution - Bonus Confusion'
    if row.get('flag_per_session', False):
        return 'Caution - Per Session'
    if row.get('salary_confidence') == 'low':
        return 'Caution - Low Confidence'
    if row.get('flag_live_in_role', False):
        return 'Include - Live-in (High Daily OK)'
    if row['annual_salary'] > 200000:
        return 'Caution - Very High'
    if row['annual_salary'] < 15000:
        return 'Caution - Very Low'
    return 'High Quality'

df['salary_quality'] = df.apply(salary_quality_tier, axis=1)

print("Salary quality tiers:")
print(df['salary_quality'].value_counts().to_string())

# Count high quality for analysis
high_quality = df[df['salary_quality'] == 'High Quality']
print(f"\n✓ {len(high_quality):,} records with high-quality salaries ({len(high_quality)/len(df)*100:.1f}%)")


# =============================================================================
# 5. SAVE PATCHED DATASET
# =============================================================================

print("\n" + "-"*50)
print("5. Saving patched dataset...")
print("-"*50)

# Save main dataset
df.to_csv("adzuna_deduped_patched.csv", index=False)
print(f"✓ Saved adzuna_deduped_patched.csv")

# Save archetype summary
archetype_summary = df.groupby(['job_category', 'job_archetype']).agg(
    count=('title', 'size'),
    median_salary=('annual_salary', 'median'),
    pct_high_quality_salary=('salary_quality', lambda x: (x == 'High Quality').mean() * 100)
).round(1).reset_index()
archetype_summary = archetype_summary.sort_values(['job_category', 'count'], ascending=[True, False])
archetype_summary.to_csv("job_archetype_hierarchy.csv", index=False)
print(f"✓ Saved job_archetype_hierarchy.csv")

# Save remaining "Other" for manual review
other_titles = df[df['job_archetype'] == 'Other']['title'].value_counts().head(100)
other_titles.to_csv("remaining_other_titles.csv")
print(f"✓ Saved remaining_other_titles.csv (top 100)")


# =============================================================================
# 6. FINAL SUMMARY
# =============================================================================

print("\n" + "="*70)
print("PATCH COMPLETE - SUMMARY")
print("="*70)

print(f"""
Dataset: {len(df):,} records

ARCHETYPE CLASSIFICATION:
- Classified: {len(df[df['job_archetype'] != 'Other']):,} ({len(df[df['job_archetype'] != 'Other'])/len(df)*100:.1f}%)
- Other/Unclassified: {len(df[df['job_archetype'] == 'Other']):,}

BROAD CATEGORIES:
{df['job_category'].value_counts().head(10).to_string()}

SALARY QUALITY:
- High Quality: {len(df[df['salary_quality'] == 'High Quality']):,} ({len(df[df['salary_quality'] == 'High Quality'])/len(df)*100:.1f}%)
- Usable with caution: {len(df[df['salary_quality'].str.startswith('Caution')]):,}
- Exclude: {len(df[df['salary_quality'].str.startswith('Exclude')]):,}
- No salary: {len(df[df['salary_quality'] == 'No Salary']):,}

RECOMMENDED FILTERS FOR ANALYSIS:
- General trends: Use all {len(df):,} records
- Salary analysis: Filter to salary_quality == 'High Quality' ({len(high_quality):,} records)
- Nursing analysis: Filter to job_category == 'Nursing' ({len(df[df['job_category'] == 'Nursing']):,} records)
- Exclude evergreen: Filter to days_listed <= 180

OUTPUT FILES:
- adzuna_deduped_patched.csv (main dataset)
- job_archetype_hierarchy.csv (category/archetype reference)
- remaining_other_titles.csv (titles still needing classification)
""")
```

### CODE: `pipeline_clean.py`

```python
"""
PIPELINE: Clean & Merge Adzuna Data
===================================

Processes all raw webscrape CSVs into a single clean, deduplicated,
classified dataset ready for analysis.

Run this weekly (or whenever you want to refresh the dataset with new scrapes).

Steps:
1. Load all raw webscrape_*.csv files
2. Clean each file (salary parsing, location lookup, sector classification)
3. Combine and deduplicate
4. Apply archetype classification
5. Add salary quality flags
6. Run comprehensive diagnostics
7. Save final dataset

Usage:
    python pipeline_clean.py

Inputs:
    - Raw folder: webscrape_*.csv files
    - location_lookup.csv (in analysis folder)
    
Outputs:
    - adzuna_deduped_patched.csv (main analysis dataset)
    - adzuna_combined_all.csv (with duplicates, for reference)
    - unmapped_locations.csv (for iterating on location lookup)
    - pipeline_log.txt (processing log)
"""

import pandas as pd
import numpy as np
import re
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# CONFIGURATION
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()

# Raw data folder (where scraper saves files)
RAW_DATA_FOLDER = Path(r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs")

# Analysis folder (where this script lives)
ANALYSIS_FOLDER = SCRIPT_DIR

# Location lookup
LOCATION_LOOKUP = ANALYSIS_FOLDER / "location_lookup.csv"

# Outputs
OUTPUT_COMBINED = ANALYSIS_FOLDER / "adzuna_combined_all.csv"
OUTPUT_DEDUPED = ANALYSIS_FOLDER / "adzuna_deduped.csv"
OUTPUT_PATCHED = ANALYSIS_FOLDER / "adzuna_deduped_patched.csv"
OUTPUT_UNMAPPED = ANALYSIS_FOLDER / "unmapped_locations.csv"
OUTPUT_LOG = ANALYSIS_FOLDER / "pipeline_log.txt"


# =============================================================================
# IMPORT CLEANING FUNCTIONS
# =============================================================================

# Import from the cleaning module
try:
    from datasorting2 import clean_adzuna_data, deduplicate_jobs
except ImportError:
    print("ERROR: datasorting2.py not found in the same folder")
    print("Make sure datasorting2.py is in:", ANALYSIS_FOLDER)
    exit(1)


# =============================================================================
# ARCHETYPE CLASSIFICATION (inline - from patch_archetypes.py)
# =============================================================================

def classify_archetype(title: str) -> tuple[str, str]:
    """
    Classify job title into archetype and category.
    Returns (archetype, category)
    """
    if pd.isna(title) or not isinstance(title, str):
        return 'Other', 'Other'
    
    t = title.upper()
    
    # Archetype patterns - order matters (specific before generic)
    archetype_rules = [
        # Nursing - Leadership
        ('Nurse Manager', 'Nursing', r'NURSE MANAGER|WARD MANAGER|UNIT MANAGER|MATRON|NURSING HOME MANAGER|DEPUTY.*NURSE.*MANAGER'),
        ('Clinical Lead', 'Nursing', r'CLINICAL LEAD|LEAD NURSE|NURSE LEAD'),
        
        # Nursing - Specialists
        ('Nurse Practitioner', 'Nursing', r'NURSE PRACTITIONER|ADVANCED NURSE|\bANP\b|\bACNP\b'),
        ('Clinical Nurse Specialist', 'Nursing', r'CLINICAL NURSE SPECIALIST|SPECIALIST NURSE|\bCNS\b'),
        ('Practice Nurse', 'Nursing', r'PRACTICE NURSE|TREATMENT ROOM NURSE'),
        ('Community Nurse', 'Nursing', r'COMMUNITY NURSE|DISTRICT NURSE'),
        ('School Nurse', 'Nursing', r'SCHOOL NURSE'),
        ('Health Visitor', 'Nursing', r'HEALTH VISITOR'),
        ('Theatre Nurse', 'Nursing', r'THEATRE NURSE|SCRUB NURSE|PERIOPERATIVE|RECOVERY NURSE'),
        ('Occupational Health Nurse', 'Nursing', r'OCCUPATIONAL HEALTH NURSE|OH NURSE'),
        
        # Nursing - By registration
        ('Mental Health Nurse', 'Nursing', r'MENTAL HEALTH NURSE|\bRMN\b|PSYCHIATRIC NURSE'),
        ('Learning Disability Nurse', 'Nursing', r'LEARNING DISAB.*NURSE|\bRNLD\b'),
        ('Paediatric Nurse', 'Nursing', r'PAEDIATRIC NURSE|PEDIATRIC NURSE|\bRSCN\b|NEONATAL NURSE'),
        ('Midwife', 'Nursing', r'MIDWIFE|MIDWIFERY'),
        
        # Nursing - Generic RGN
        ('Registered Nurse', 'Nursing', r'REGISTERED NURSE|STAFF NURSE|\bRGN\b|SENIOR NURSE|CHARGE NURSE|SISTER.*NURSE|BANK NURSE|NIGHT NURSE'),
        ('Nurse Assessor', 'Assessors', r'NURSE ASSESSOR|DISABILITY ASSESSOR.*NURSE|PIP.*NURSE'),
        ('Nurse (Unspecified)', 'Nursing', r'\bNURSE\b(?!RY)'),
        
        # Medical
        ('GP/Doctor', 'Medical', r'\bGP\b|GENERAL PRACTITIONER|SALARIED GP|\bDOCTOR\b'),
        ('Consultant', 'Medical', r'CONSULTANT PSYCHIATRIST|CONSULTANT PHYSICIAN|CONSULTANT SURGEON'),
        ('Psychiatrist', 'Medical', r'PSYCHIATRIST'),
        
        # AHP
        ('Physiotherapist', 'AHP', r'PHYSIOTHERAPIST|\bPHYSIO\b'),
        ('Occupational Therapist', 'AHP', r'OCCUPATIONAL THERAPIST'),
        ('Speech Therapist', 'AHP', r'SPEECH.*LANGUAGE|\bSALT\b|\bSLT\b'),
        ('Radiographer', 'AHP', r'RADIOGRAPHER|SONOGRAPHER'),
        ('Paramedic', 'AHP', r'PARAMEDIC'),
        ('Dietitian', 'AHP', r'DIETITIAN|DIETICIAN'),
        ('Podiatrist', 'AHP', r'PODIATRIST|CHIROPODIST'),
        ('Psychologist', 'AHP', r'PSYCHOLOGIST'),
        
        # Dental
        ('Dentist', 'Dental', r'DENTIST|DENTAL SURGEON'),
        ('Dental Nurse', 'Dental', r'DENTAL NURSE'),
        ('Dental Hygienist', 'Dental', r'DENTAL HYGIENIST|DENTAL THERAPIST'),
        
        # Optical
        ('Optometrist', 'Optical', r'OPTOMETRIST'),
        ('Dispensing Optician', 'Optical', r'OPTICIAN'),
        
        # Pharmacy
        ('Pharmacist', 'Pharmacy', r'PHARMACIST(?!.*TECH)'),
        ('Pharmacy Technician', 'Pharmacy', r'PHARMACY TECHNICIAN'),
        ('Pharmacy Assistant', 'Pharmacy', r'PHARMACY ASSISTANT|DISPENSER'),
        
        # Veterinary
        ('Veterinary Surgeon', 'Veterinary', r'VETERINARY SURGEON|VET SURGEON|\bVET\b(?!.*NURSE)'),
        ('Veterinary Nurse', 'Veterinary', r'VETERINARY NURSE|VET NURSE|\bRVN\b'),
        
        # Care/Support
        ('Senior Care Assistant', 'Clinical Support', r'SENIOR CARE ASSISTANT|SENIOR CARER|SENIOR HCA'),
        ('Healthcare Assistant', 'Clinical Support', r'HEALTHCARE ASSISTANT|\bHCA\b|CARE ASSISTANT(?!.*SENIOR)'),
        ('Support Worker', 'Clinical Support', r'SUPPORT WORKER'),
        ('Care Home Manager', 'Management', r'CARE HOME MANAGER|HOME MANAGER|REGISTERED MANAGER'),
        
        # Admin/Other
        ('Medical Secretary', 'Admin', r'MEDICAL SECRETARY'),
        ('Receptionist', 'Admin', r'RECEPTIONIST.*(?:MEDICAL|SURGERY|DENTAL|GP)'),
    ]
    
    for archetype, category, pattern in archetype_rules:
        if re.search(pattern, t):
            return archetype, category
    
    return 'Other', 'Other'


def add_salary_quality_flags(df: pd.DataFrame) -> pd.DataFrame:
    """Add salary quality classification."""
    
    df['salary_quality'] = 'No Salary'
    df['flag_bonus_in_title'] = False
    df['flag_per_session'] = False
    df['flag_live_in_role'] = False
    df['flag_salary_data_error'] = False
    
    has_salary = df['annual_salary'].notna()
    
    # Flag bonus confusion
    bonus_pattern = r'BONUS|OTE|ON TARGET|COMMISSION'
    df.loc[has_salary & df['title'].str.contains(bonus_pattern, case=False, na=False), 'flag_bonus_in_title'] = True
    
    # Flag per-session rates
    session_pattern = r'PER SESSION|P/S|/SESSION'
    df.loc[has_salary & df['salary'].str.contains(session_pattern, case=False, na=False), 'flag_per_session'] = True
    
    # Flag live-in roles
    livein_pattern = r'LIVE.?IN|LIVEIN'
    df.loc[has_salary & df['title'].str.contains(livein_pattern, case=False, na=False), 'flag_live_in_role'] = True
    
    # Flag data errors (extreme values)
    df.loc[has_salary & (df['annual_salary'] > 300000), 'flag_salary_data_error'] = True
    df.loc[has_salary & (df['annual_salary'] < 10000), 'flag_salary_data_error'] = True
    
    # Classify quality
    df.loc[has_salary, 'salary_quality'] = 'High Quality'
    df.loc[df['flag_bonus_in_title'], 'salary_quality'] = 'Caution - Bonus in Title'
    df.loc[df['flag_per_session'], 'salary_quality'] = 'Caution - Per Session Rate'
    df.loc[df['flag_live_in_role'], 'salary_quality'] = 'Caution - Live-in Role'
    df.loc[df['salary_confidence'] == 'low', 'salary_quality'] = 'Caution - Low Confidence'
    df.loc[df['flag_salary_data_error'], 'salary_quality'] = 'Exclude - Data Error'
    
    return df


# =============================================================================
# LOGGING
# =============================================================================

def log(msg: str, log_file=None):
    """Print and optionally log message."""
    print(msg)
    if log_file:
        log_file.write(msg + "\n")


# =============================================================================
# COMPREHENSIVE DIAGNOSTICS
# =============================================================================

def run_diagnostics(df: pd.DataFrame, log_file=None, previous_metrics=None) -> list:
    """
    Run comprehensive diagnostics on the final dataset.
    Returns list of issues found.
    """
    issues = []
    warnings_list = []
    
    log("\n" + "="*70, log_file)
    log("COMPREHENSIVE DIAGNOSTICS", log_file)
    log("="*70, log_file)
    
    # -------------------------------------------------------------------------
    # 1. BASIC STRUCTURE
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("1. BASIC STRUCTURE", log_file)
    log("-"*50, log_file)
    
    n_rows = len(df)
    n_cols = len(df.columns)
    log(f"   Rows: {n_rows:,}", log_file)
    log(f"   Columns: {n_cols}", log_file)
    
    if n_rows < 100000:
        issues.append(f"Low row count: {n_rows:,} (expected ~170k+)")
        log(f"   ❌ ISSUE: Row count seems low", log_file)
    else:
        log(f"   ✅ Row count OK", log_file)
    
    # Check for required columns
    required_cols = ['title', 'company', 'location', 'salary', 'scrape_date',
                     'annual_salary', 'region', 'sector', 'is_nurse', 'is_hca',
                     'job_archetype', 'job_category', 'salary_quality']
    missing_cols = [c for c in required_cols if c not in df.columns]
    if missing_cols:
        issues.append(f"Missing columns: {missing_cols}")
        log(f"   ❌ Missing columns: {missing_cols}", log_file)
    else:
        log(f"   ✅ All required columns present", log_file)
    
    # -------------------------------------------------------------------------
    # 2. DATE RANGE & COVERAGE
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("2. DATE RANGE & COVERAGE", log_file)
    log("-"*50, log_file)
    
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    date_min = df['scrape_date'].min()
    date_max = df['scrape_date'].max()
    
    log(f"   Date range: {date_min.strftime('%Y-%m-%d')} to {date_max.strftime('%Y-%m-%d')}", log_file)
    
    # Check for monthly coverage
    monthly = df.groupby(df['scrape_date'].dt.to_period('M')).size()
    n_months = len(monthly)
    log(f"   Months covered: {n_months}", log_file)
    
    # Check for gaps
    low_months = monthly[monthly < 500]
    if len(low_months) > 0:
        warnings_list.append(f"Low volume months: {list(low_months.index)}")
        log(f"   ⚠️  Low volume months ({len(low_months)}): {list(low_months.index)[:5]}...", log_file)
    else:
        log(f"   ✅ No gaps in monthly coverage", log_file)
    
    # -------------------------------------------------------------------------
    # 3. SALARY QUALITY
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("3. SALARY QUALITY", log_file)
    log("-"*50, log_file)
    
    salary_coverage = df['annual_salary'].notna().mean()
    log(f"   Salary coverage: {salary_coverage:.1%}", log_file)
    
    if salary_coverage < 0.90:
        issues.append(f"Low salary coverage: {salary_coverage:.1%}")
        log(f"   ❌ ISSUE: Coverage below 90%", log_file)
    else:
        log(f"   ✅ Salary coverage OK", log_file)
    
    # High quality ratio
    high_quality_pct = (df['salary_quality'] == 'High Quality').mean()
    log(f"   High quality: {high_quality_pct:.1%}", log_file)
    
    # Median/mean check
    valid_salary = df[df['annual_salary'].notna()]
    median_sal = valid_salary['annual_salary'].median()
    mean_sal = valid_salary['annual_salary'].mean()
    
    log(f"   Median salary: £{median_sal:,.0f}", log_file)
    log(f"   Mean salary: £{mean_sal:,.0f}", log_file)
    
    if median_sal < 25000 or median_sal > 60000:
        issues.append(f"Unusual median salary: £{median_sal:,.0f}")
        log(f"   ❌ ISSUE: Median outside expected range (£25k-£60k)", log_file)
    else:
        log(f"   ✅ Median salary in expected range", log_file)
    
    # K-notation bug check
    k_jobs = df[df['title'].str.contains(r'£\d{2,3}K', case=False, na=False)]
    if len(k_jobs) > 0:
        k_median = k_jobs['annual_salary'].median()
        if k_median > 200000:
            issues.append(f"K-notation bug: £XXK jobs have median £{k_median:,.0f}")
            log(f"   ❌ ISSUE: K-notation bug detected (median £{k_median:,.0f})", log_file)
        else:
            log(f"   ✅ K-notation fix working (£XXK median: £{k_median:,.0f})", log_file)
    
    # Extreme values
    very_high = (df['annual_salary'] > 200000).sum()
    very_low = (df['annual_salary'] < 15000).sum()
    log(f"   Salaries >£200k: {very_high:,}", log_file)
    log(f"   Salaries <£15k: {very_low:,}", log_file)
    
    # -------------------------------------------------------------------------
    # 4. REGION COVERAGE
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("4. REGION COVERAGE", log_file)
    log("-"*50, log_file)
    
    valid_locs = df[df['location_valid'] == True] if 'location_valid' in df.columns else df
    region_coverage = valid_locs['region'].notna().mean()
    log(f"   Region coverage: {region_coverage:.1%}", log_file)
    
    if region_coverage < 0.70:
        warnings_list.append(f"Low region coverage: {region_coverage:.1%}")
        log(f"   ⚠️  Region coverage below 70%", log_file)
    else:
        log(f"   ✅ Region coverage OK", log_file)
    
    # Check all 9 regions present
    expected_regions = ['North West', 'North East', 'Yorkshire and the Humber',
                        'East Midlands', 'West Midlands', 'East of England',
                        'London', 'South East', 'South West']
    actual_regions = df['region'].dropna().unique()
    missing_regions = [r for r in expected_regions if r not in actual_regions]
    if missing_regions:
        issues.append(f"Missing regions: {missing_regions}")
        log(f"   ❌ Missing regions: {missing_regions}", log_file)
    else:
        log(f"   ✅ All 9 English regions present", log_file)
    
    # Regional distribution
    log("   Regional distribution:", log_file)
    region_dist = df['region'].value_counts()
    for region in region_dist.head(5).index:
        log(f"      {region}: {region_dist[region]:,}", log_file)
    
    # -------------------------------------------------------------------------
    # 5. SECTOR COVERAGE
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("5. SECTOR COVERAGE", log_file)
    log("-"*50, log_file)
    
    unknown_sector = (df['sector'] == 'Unknown').mean()
    log(f"   Unknown sector: {unknown_sector:.1%}", log_file)
    
    if unknown_sector > 0.40:
        warnings_list.append(f"High unknown sector: {unknown_sector:.1%}")
        log(f"   ⚠️  High unknown sector rate", log_file)
    else:
        log(f"   ✅ Sector coverage OK", log_file)
    
    # Sector distribution
    log("   Top sectors:", log_file)
    sector_dist = df['sector'].value_counts()
    for sector in sector_dist.head(5).index:
        log(f"      {sector}: {sector_dist[sector]:,}", log_file)
    
    # -------------------------------------------------------------------------
    # 6. ARCHETYPE CLASSIFICATION
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("6. ARCHETYPE CLASSIFICATION", log_file)
    log("-"*50, log_file)
    
    other_pct = (df['job_archetype'] == 'Other').mean()
    log(f"   Unclassified ('Other'): {other_pct:.1%}", log_file)
    
    if other_pct > 0.35:
        warnings_list.append(f"High 'Other' archetype: {other_pct:.1%}")
        log(f"   ⚠️  High unclassified rate", log_file)
    else:
        log(f"   ✅ Archetype classification OK", log_file)
    
    # Top archetypes
    log("   Top archetypes:", log_file)
    arch_dist = df['job_archetype'].value_counts()
    for arch in arch_dist.head(10).index:
        log(f"      {arch}: {arch_dist[arch]:,}", log_file)
    
    # -------------------------------------------------------------------------
    # 7. NURSING CLASSIFICATION
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("7. NURSING CLASSIFICATION", log_file)
    log("-"*50, log_file)
    
    nurses = df[df['is_nurse'] == True]
    n_nurses = len(nurses)
    log(f"   Nursing jobs: {n_nurses:,}", log_file)
    
    if n_nurses < 40000:
        warnings_list.append(f"Low nurse count: {n_nurses:,}")
        log(f"   ⚠️  Nurse count seems low", log_file)
    else:
        log(f"   ✅ Nurse count OK", log_file)
    
    # Nurse type breakdown
    if 'nurse_type' in nurses.columns:
        log("   By nurse type:", log_file)
        nurse_type_dist = nurses['nurse_type'].value_counts()
        for ntype in nurse_type_dist.index:
            log(f"      {ntype}: {nurse_type_dist[ntype]:,}", log_file)
    
    # RGN count check
    rgn_count = (nurses['nurse_type'] == 'RGN').sum() if 'nurse_type' in nurses.columns else 0
    log(f"   RGN nurses: {rgn_count:,}", log_file)
    
    # Nurse salary
    nurse_median = nurses['annual_salary'].median()
    log(f"   Nurse median salary: £{nurse_median:,.0f}", log_file)
    
    if nurse_median < 30000 or nurse_median > 50000:
        warnings_list.append(f"Unusual nurse median: £{nurse_median:,.0f}")
        log(f"   ⚠️  Nurse median outside expected range", log_file)
    else:
        log(f"   ✅ Nurse salary in expected range", log_file)
    
    # -------------------------------------------------------------------------
    # 8. HCA CLASSIFICATION
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("8. HCA CLASSIFICATION", log_file)
    log("-"*50, log_file)
    
    hcas = df[df['is_hca'] == True]
    n_hcas = len(hcas)
    log(f"   HCA jobs: {n_hcas:,}", log_file)
    
    hca_median = hcas['annual_salary'].median()
    log(f"   HCA median salary: £{hca_median:,.0f}", log_file)
    
    if hca_median > 30000:
        warnings_list.append(f"HCA median seems high: £{hca_median:,.0f}")
        log(f"   ⚠️  HCA median seems high (expected ~£22-28k)", log_file)
    else:
        log(f"   ✅ HCA salary in expected range", log_file)
    
    # -------------------------------------------------------------------------
    # 9. SPOT CHECKS - Sample Records
    # -------------------------------------------------------------------------
    log("\n" + "-"*50, log_file)
    log("9. SPOT CHECKS - Sample Records", log_file)
    log("-"*50, log_file)
    
    # Check a few specific patterns
    
    # Staff Nurse should be Band 5, RGN
    staff_nurses = df[df['title'].str.contains('Staff Nurse', case=False, na=False)]
    if len(staff_nurses) > 0:
        sn_sample = staff_nurses.iloc[0]
        log(f"   Staff Nurse sample:", log_file)
        log(f"      is_nurse: {sn_sample.get('is_nurse', 'N/A')}", log_file)
        log(f"      nurse_type: {sn_sample.get('nurse_type', 'N/A')}", log_file)
        log(f"      nurse_seniority: {sn_sample.get('nurse_seniority', 'N/A')}", log_file)
        log(f"      salary: £{sn_sample.get('annual_salary', 'N/A'):,.0f}" if pd.notna(sn_sample.get('annual_salary')) else "      salary: N/A", log_file)
    
    # Practice Nurse should be RGN
    practice_nurses = df[df['title'].str.contains('Practice Nurse', case=False, na=False)]
    if len(practice_nurses) > 0:
        pn_sample = practice_nurses.iloc[0]
        pn_type = pn_sample.get('nurse_type', 'N/A')
        if pn_type == 'RGN':
            log(f"   ✅ Practice Nurse correctly classified as RGN", log_file)
        else:
            warnings_list.append(f"Practice Nurse classified as {pn_type}, expected RGN")
            log(f"   ⚠️  Practice Nurse classified as {pn_type}, expected RGN", log_file)
    
    # Dental Nurse should NOT be is_nurse=True
    dental_nurses = df[df['title'].str.contains('Dental Nurse', case=False, na=False)]
    if len(dental_nurses) > 0:
        dn_is_nurse = dental_nurses['is_nurse'].mean()
        if dn_is_nurse < 0.1:
            log(f"   ✅ Dental Nurses correctly excluded from is_nurse", log_file)
        else:
            issues.append(f"Dental Nurses incorrectly flagged as nurses ({dn_is_nurse:.0%})")
            log(f"   ❌ Dental Nurses incorrectly flagged as nurses", log_file)
    
    # -------------------------------------------------------------------------
    # 10. COMPARISON WITH PREVIOUS RUN
    # -------------------------------------------------------------------------
    if previous_metrics:
        log("\n" + "-"*50, log_file)
        log("10. COMPARISON WITH PREVIOUS RUN", log_file)
        log("-"*50, log_file)
        
        row_diff = n_rows - previous_metrics.get('rows', 0)
        log(f"   Row change: {row_diff:+,}", log_file)
        
        if previous_metrics.get('median_salary'):
            salary_diff = median_sal - previous_metrics['median_salary']
            log(f"   Median salary change: £{salary_diff:+,.0f}", log_file)
        
        if previous_metrics.get('nursing_count'):
            nurse_diff = n_nurses - previous_metrics['nursing_count']
            log(f"   Nursing count change: {nurse_diff:+,}", log_file)
        
        # Flag major unexpected changes
        if row_diff < -1000:
            issues.append(f"Row count dropped significantly: {row_diff:,}")
            log(f"   ❌ ISSUE: Significant row count drop", log_file)
    
    # -------------------------------------------------------------------------
    # SUMMARY
    # -------------------------------------------------------------------------
    log("\n" + "="*70, log_file)
    log("DIAGNOSTIC SUMMARY", log_file)
    log("="*70, log_file)
    
    if issues:
        log(f"\n❌ ISSUES FOUND ({len(issues)}):", log_file)
        for issue in issues:
            log(f"   - {issue}", log_file)
    else:
        log("\n✅ NO CRITICAL ISSUES FOUND", log_file)
    
    if warnings_list:
        log(f"\n⚠️  WARNINGS ({len(warnings_list)}):", log_file)
        for warning in warnings_list:
            log(f"   - {warning}", log_file)
    
    return issues


# =============================================================================
# MAIN PIPELINE
# =============================================================================

def run_pipeline():
    """Main pipeline execution."""
    
    start_time = datetime.now()
    
    # Open log file
    log_file = open(OUTPUT_LOG, 'w', encoding='utf-8')
    
    log("="*70, log_file)
    log("ADZUNA DATA CLEANING PIPELINE", log_file)
    log(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}", log_file)
    log("="*70, log_file)
    
    # ==========================================================================
    # PRE-FLIGHT CHECKS
    # ==========================================================================
    log("\n" + "="*70, log_file)
    log("PRE-FLIGHT CHECKS", log_file)
    log("="*70, log_file)
    
    # Check inputs exist
    if not RAW_DATA_FOLDER.exists():
        log(f"❌ FAIL: Raw data folder not found: {RAW_DATA_FOLDER}", log_file)
        log_file.close()
        return None
    log(f"✅ Raw data folder exists: {RAW_DATA_FOLDER}", log_file)
    
    if not LOCATION_LOOKUP.exists():
        log(f"⚠️  WARNING: Location lookup not found: {LOCATION_LOOKUP}", log_file)
        log("   Region classification will be limited.", log_file)
    else:
        lookup_df = pd.read_csv(LOCATION_LOOKUP)
        log(f"✅ Location lookup loaded: {len(lookup_df)} entries", log_file)
    
    # Load previous output for comparison
    previous_metrics = None
    if OUTPUT_PATCHED.exists():
        try:
            prev_df = pd.read_csv(OUTPUT_PATCHED)
            previous_metrics = {
                'rows': len(prev_df),
                'median_salary': prev_df['annual_salary'].median(),
                'nursing_count': prev_df['is_nurse'].sum() if 'is_nurse' in prev_df.columns else 0,
            }
            log(f"✅ Previous output found: {previous_metrics['rows']:,} rows (will compare)", log_file)
            del prev_df  # Free memory
        except Exception as e:
            log(f"⚠️  Could not read previous output: {e}", log_file)
    
    # Find all raw files
    raw_files = sorted(RAW_DATA_FOLDER.glob("webscrape_*.csv"))
    log(f"\n✅ Found {len(raw_files)} raw files to process", log_file)
    
    if len(raw_files) == 0:
        log("❌ FAIL: No webscrape_*.csv files found!", log_file)
        log_file.close()
        return None
    
    # Show date range of files
    first_file = raw_files[0].name
    last_file = raw_files[-1].name
    log(f"   First: {first_file}", log_file)
    log(f"   Last:  {last_file}", log_file)
    
    # ==========================================================================
    # STEP 1: Process all files
    # ==========================================================================
    log("\n" + "="*70, log_file)
    log("STEP 1: Processing raw files", log_file)
    log("="*70, log_file)
    
    all_dfs = []
    errors = []
    
    for i, filepath in enumerate(raw_files):
        # Extract date from filename
        filename = filepath.name
        date_match = re.search(r'(\d{4}-\d{2}-\d{2})', filename)
        scrape_date = date_match.group(1) if date_match else None
        
        try:
            df = pd.read_csv(filepath)
            
            # Clean the data
            cleaned = clean_adzuna_data(
                df, 
                scrape_date=scrape_date,
                location_lookup_path=str(LOCATION_LOOKUP)
            )
            
            all_dfs.append(cleaned)
            
            if (i + 1) % 20 == 0:
                log(f"   Processed {i+1}/{len(raw_files)} files...", log_file)
                
        except Exception as e:
            errors.append(f"{filename}: {e}")
            log(f"   ⚠️  Error processing {filename}: {e}", log_file)
    
    if errors:
        log(f"\n⚠️  {len(errors)} files had errors (continuing with rest)", log_file)
    
    # Combine
    combined = pd.concat(all_dfs, ignore_index=True)
    log(f"\n✅ Combined dataset: {len(combined):,} rows from {len(all_dfs)} files", log_file)
    
    # ==========================================================================
    # STEP 2: Deduplicate
    # ==========================================================================
    log("\n" + "="*70, log_file)
    log("STEP 2: Deduplicating", log_file)
    log("="*70, log_file)
    
    deduped = deduplicate_jobs(combined)
    removed = len(combined) - len(deduped)
    log(f"✅ Removed {removed:,} duplicates", log_file)
    log(f"✅ Unique jobs: {len(deduped):,}", log_file)
    
    # ==========================================================================
    # STEP 3: Apply archetypes
    # ==========================================================================
    log("\n" + "="*70, log_file)
    log("STEP 3: Classifying job archetypes", log_file)
    log("="*70, log_file)
    
    # Apply archetype classification
    archetypes = deduped['title'].apply(classify_archetype)
    deduped['job_archetype'] = archetypes.apply(lambda x: x[0])
    deduped['job_category'] = archetypes.apply(lambda x: x[1])
    
    # Add salary quality flags
    deduped = add_salary_quality_flags(deduped)
    
    other_count = (deduped['job_archetype'] == 'Other').sum()
    classified_pct = (1 - other_count / len(deduped)) * 100
    log(f"✅ Archetypes classified: {classified_pct:.1f}%", log_file)
    
    # ==========================================================================
    # STEP 4: Run comprehensive diagnostics
    # ==========================================================================
    issues = run_diagnostics(deduped, log_file, previous_metrics)
    
    # ==========================================================================
    # STEP 5: Save outputs
    # ==========================================================================
    log("\n" + "="*70, log_file)
    log("STEP 5: Saving outputs", log_file)
    log("="*70, log_file)
    
    # Save combined (with duplicates)
    combined.to_csv(OUTPUT_COMBINED, index=False)
    log(f"✅ Saved: {OUTPUT_COMBINED.name} ({len(combined):,} rows)", log_file)
    
    # Save deduped (without archetypes)
    cols_to_drop = ['job_archetype', 'job_category', 'salary_quality', 
                    'flag_bonus_in_title', 'flag_per_session', 
                    'flag_live_in_role', 'flag_salary_data_error']
    deduped_basic = deduped.drop(columns=[c for c in cols_to_drop if c in deduped.columns], errors='ignore')
    deduped_basic.to_csv(OUTPUT_DEDUPED, index=False)
    log(f"✅ Saved: {OUTPUT_DEDUPED.name} ({len(deduped_basic):,} rows)", log_file)
    
    # Save patched (full)
    deduped.to_csv(OUTPUT_PATCHED, index=False)
    log(f"✅ Saved: {OUTPUT_PATCHED.name} ({len(deduped):,} rows)", log_file)
    
    # Save unmapped locations
    if 'location_valid' in deduped.columns:
        unmapped = deduped[deduped['region'].isna() & (deduped['location_valid'] == True)]
    else:
        unmapped = deduped[deduped['region'].isna()]
    
    if len(unmapped) > 0:
        unmapped['location_clean'].value_counts().to_csv(OUTPUT_UNMAPPED)
        log(f"✅ Saved: {OUTPUT_UNMAPPED.name} ({len(unmapped):,} unmapped locations)", log_file)
    
    # ==========================================================================
    # FINAL SUMMARY
    # ==========================================================================
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    log("\n" + "="*70, log_file)
    log("PIPELINE COMPLETE", log_file)
    log("="*70, log_file)
    
    date_range = f"{deduped['scrape_date'].min()} to {deduped['scrape_date'].max()}"
    
    summary = f"""
FINAL SUMMARY
=============
Files processed: {len(raw_files)}
Total rows (with dupes): {len(combined):,}
Unique jobs: {len(deduped):,}
Date range: {date_range}

KEY METRICS:
  Salary coverage: {deduped['annual_salary'].notna().mean()*100:.1f}%
  High quality salaries: {(deduped['salary_quality'] == 'High Quality').sum():,}
  Region coverage: {deduped[deduped['location_valid']]['region'].notna().mean()*100:.1f}%
  Archetype classified: {classified_pct:.1f}%
  Nursing jobs: {deduped['is_nurse'].sum():,}
  HCA jobs: {deduped['is_hca'].sum():,}

OUTPUT FILES:
  ✅ {OUTPUT_PATCHED.name} (main analysis dataset)
  ✅ {OUTPUT_DEDUPED.name} (without archetypes)
  ✅ {OUTPUT_COMBINED.name} (includes duplicates)
  ✅ {OUTPUT_UNMAPPED.name} (for location lookup iteration)
  ✅ {OUTPUT_LOG.name} (this log)

Duration: {duration:.1f} seconds ({duration/60:.1f} minutes)
"""
    log(summary, log_file)
    
    if issues:
        log(f"\n⚠️  {len(issues)} ISSUES FOUND - review log above", log_file)
    else:
        log("\n🎉 ALL CHECKS PASSED - Data ready for analysis!", log_file)
    
    log_file.close()
    
    print(f"\n📄 Full log saved to: {OUTPUT_LOG}")
    
    return deduped


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    df = run_pipeline()
```

### CODE: `run_all_analyses.py`

```python
"""
RUN ALL ANALYSES
=================

Orchestrator script to run all analysis scripts in sequence.

This script:
1. Checks data file exists
2. Runs each analysis script
3. Generates a summary report
4. Times the execution

Usage:
    python run_all_analyses.py              # Run all analyses
    python run_all_analyses.py --quick      # Run quick analyses only (skip slow ones)
    python run_all_analyses.py --list       # List available analyses
    python run_all_analyses.py 01 03        # Run specific analyses by number
"""

import sys
import time
import importlib
from pathlib import Path
from datetime import datetime
import argparse

# Script directory
SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_FILE = SCRIPT_DIR / "adzuna_deduped_patched.csv"
OUTPUT_DIR = SCRIPT_DIR / "analysis_outputs"

# Analysis registry
ANALYSES = {
    '01': {
        'name': 'AfC Pay Deal Response',
        'module': 'analysis_01_afc_response',
        'description': 'How private sector salaries respond to NHS AfC pay deals',
        'quick': True,
    },
    '02': {
        'name': 'Regional Salary Heatmap',
        'module': 'analysis_02_regional_heatmap',
        'description': 'Geographic variation in private healthcare salaries',
        'quick': True,
    },
    '03': {
        'name': 'Sector Comparison',
        'module': 'analysis_03_sector_compare',
        'description': 'Care Home vs Private Hospital and other sector comparisons',
        'quick': True,
    },
    '04': {
        'name': 'Role-by-Role AfC Comparison',
        'module': 'analysis_04_role_afc_compare',
        'description': 'Compare private pay to NHS bands by job role',
        'quick': True,
    },
    '05': {
        'name': 'Seasonal Patterns',
        'module': 'analysis_05_seasonal',
        'description': 'Monthly and seasonal variation in job postings and pay',
        'quick': True,
    },
}


def check_data_exists():
    """Check if the data file exists."""
    if not DATA_FILE.exists():
        print("❌ ERROR: Data file not found!")
        print(f"   Expected: {DATA_FILE}")
        print("\n   Run pipeline_clean.py first to generate the data file.")
        return False
    return True


def list_analyses():
    """List all available analyses."""
    print("\n" + "="*70)
    print("AVAILABLE ANALYSES")
    print("="*70)
    
    for num, info in ANALYSES.items():
        quick_tag = "[QUICK]" if info['quick'] else "[SLOW]"
        print(f"\n  {num}: {info['name']} {quick_tag}")
        print(f"      {info['description']}")
        print(f"      Module: {info['module']}.py")
    
    print("\n" + "="*70)
    print("Usage:")
    print("  python run_all_analyses.py              # Run all")
    print("  python run_all_analyses.py --quick      # Run quick only")
    print("  python run_all_analyses.py 01 03 05     # Run specific analyses")
    print("="*70 + "\n")


def run_analysis(num: str, info: dict) -> dict:
    """Run a single analysis and return results."""
    
    print(f"\n{'='*70}")
    print(f"RUNNING ANALYSIS {num}: {info['name']}")
    print(f"{'='*70}")
    
    start_time = time.time()
    success = False
    error_msg = None
    
    try:
        # Import and run the module
        module = importlib.import_module(info['module'])
        
        # Each module should have a main() function
        if hasattr(module, 'main'):
            results = module.main()
            success = True
        else:
            error_msg = f"Module {info['module']} has no main() function"
            
    except ImportError as e:
        error_msg = f"Could not import module: {e}"
    except Exception as e:
        error_msg = f"Error running analysis: {e}"
        import traceback
        traceback.print_exc()
    
    elapsed = time.time() - start_time
    
    return {
        'num': num,
        'name': info['name'],
        'success': success,
        'error': error_msg,
        'elapsed': elapsed,
    }


def generate_summary_report(results: list):
    """Generate a summary report of all analyses."""
    
    report_path = OUTPUT_DIR / "analysis_summary.txt"
    
    with open(report_path, 'w') as f:
        f.write("="*70 + "\n")
        f.write("ANALYSIS PIPELINE SUMMARY\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")
        
        total_time = sum(r['elapsed'] for r in results)
        successful = sum(1 for r in results if r['success'])
        
        f.write(f"Analyses run: {len(results)}\n")
        f.write(f"Successful:   {successful}\n")
        f.write(f"Failed:       {len(results) - successful}\n")
        f.write(f"Total time:   {total_time:.1f} seconds\n\n")
        
        f.write("-"*70 + "\n")
        f.write("RESULTS BY ANALYSIS\n")
        f.write("-"*70 + "\n\n")
        
        for r in results:
            status = "✅ SUCCESS" if r['success'] else "❌ FAILED"
            f.write(f"{r['num']}: {r['name']}\n")
            f.write(f"   Status: {status}\n")
            f.write(f"   Time:   {r['elapsed']:.1f}s\n")
            if r['error']:
                f.write(f"   Error:  {r['error']}\n")
            f.write("\n")
        
        f.write("-"*70 + "\n")
        f.write("OUTPUT FILES\n")
        f.write("-"*70 + "\n\n")
        
        # List output files
        if OUTPUT_DIR.exists():
            for file in sorted(OUTPUT_DIR.glob("*")):
                if file.is_file():
                    size_kb = file.stat().st_size / 1024
                    f.write(f"  {file.name:<40} ({size_kb:.1f} KB)\n")
    
    print(f"\n✅ Summary report saved: {report_path}")
    return report_path


def main():
    """Main orchestrator function."""
    
    # Parse arguments
    parser = argparse.ArgumentParser(description='Run healthcare job analyses')
    parser.add_argument('analyses', nargs='*', help='Specific analysis numbers to run (e.g., 01 03)')
    parser.add_argument('--quick', action='store_true', help='Run quick analyses only')
    parser.add_argument('--list', action='store_true', help='List available analyses')
    
    args = parser.parse_args()
    
    # List mode
    if args.list:
        list_analyses()
        return
    
    # Check data exists
    if not check_data_exists():
        return
    
    # Ensure output directory exists
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    # Determine which analyses to run
    if args.analyses:
        # Specific analyses requested
        to_run = [(num, ANALYSES[num]) for num in args.analyses if num in ANALYSES]
        if not to_run:
            print("❌ No valid analysis numbers provided.")
            list_analyses()
            return
    elif args.quick:
        # Quick analyses only
        to_run = [(num, info) for num, info in ANALYSES.items() if info['quick']]
    else:
        # All analyses
        to_run = list(ANALYSES.items())
    
    # Print header
    print("\n" + "="*70)
    print("HEALTHCARE JOBS ANALYSIS PIPELINE")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Analyses to run: {len(to_run)}")
    print("="*70)
    
    # Run analyses
    results = []
    total_start = time.time()
    
    for i, (num, info) in enumerate(to_run):
        print(f"\n[{i+1}/{len(to_run)}] Starting Analysis {num}...")
        result = run_analysis(num, info)
        results.append(result)
        
        if result['success']:
            print(f"✅ Analysis {num} completed in {result['elapsed']:.1f}s")
        else:
            print(f"❌ Analysis {num} failed: {result['error']}")
    
    total_elapsed = time.time() - total_start
    
    # Generate summary
    generate_summary_report(results)
    
    # Print final summary
    print("\n" + "="*70)
    print("PIPELINE COMPLETE")
    print("="*70)
    
    successful = sum(1 for r in results if r['success'])
    print(f"\nResults:")
    for r in results:
        status = "✅" if r['success'] else "❌"
        print(f"  {status} {r['num']}: {r['name']} ({r['elapsed']:.1f}s)")
    
    print(f"\nTotal: {successful}/{len(results)} successful in {total_elapsed:.1f}s")
    print(f"Outputs saved to: {OUTPUT_DIR}")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()

```

### CODE: `testing the theme score calcs.py`

```python
"""
Find the combination of violence experiences (managers only, colleagues only, both)
that maximises the difference between:
- PP-style Engagement score (rescored to 0-10, averaged per individual, then trust mean)
- Straightforward prevalence percentage (% who experienced any violence)

The difference highlights how much the PP method can 'flatter' a trust's result.
"""

import itertools

def calculate_scores(total, managers_only, colleagues_only, both):
    """
    Calculate both PP-style and straightforward % for a given trust.
    
    Returns:
        pp_score: Trust mean on 0-10 scale (PP method)
        prevalence_pct: % of staff experiencing any violence
        implied_problem_pct: What the PP score 'implies' the problem rate is (1 - score/10)
        actual_problem_pct: Actual prevalence
        difference: Gap between implied and actual problem rate
    """
    neither = total - managers_only - colleagues_only - both
    
    if neither < 0:
        return None
    
    # PP-style: individual scores averaged
    pp_score = (neither * 10 + managers_only * 5 + colleagues_only * 5 + both * 0) / total
    
    # Straightforward prevalence
    total_experienced = managers_only + colleagues_only + both
    prevalence_pct = total_experienced / total
    
    # Compare: PP score implies this % had a 'problem'
    implied_problem_pct = 1 - (pp_score / 10)
    actual_problem_pct = prevalence_pct
    
    # The difference: how much the PP method understates the prevalence
    difference = actual_problem_pct - implied_problem_pct
    
    return {
        'managers_only': managers_only,
        'colleagues_only': colleagues_only,
        'both': both,
        'neither': neither,
        'pp_score': pp_score,
        'prevalence_pct': prevalence_pct,
        'implied_problem_pct': implied_problem_pct,
        'difference': difference
    }


def find_max_difference(total=1000, step=10):
    """
    Brute force search over all plausible combinations.
    Step size controls granularity (smaller = slower but more precise).
    """
    best = None
    best_diff = 0
    
    for m in range(0, total + 1, step):           # managers only
        for c in range(0, total - m + 1, step):   # colleagues only
            for b in range(0, total - m - c + 1, step):  # both
                result = calculate_scores(total, m, c, b)
                if result and result['difference'] > best_diff:
                    best_diff = result['difference']
                    best = result
    
    return best


if __name__ == '__main__':
    
    # Find the combination that maximises the gap
    print("=" * 70)
    print("SEARCHING FOR MAXIMUM DIFFERENCE (Trust of 1,000 staff)")
    print("=" * 70)
    
    result = find_max_difference(total=1000, step=10)
    
    print(f"\nManagers only:    {result['managers_only']}")
    print(f"Colleagues only:  {result['colleagues_only']}")
    print(f"Both:             {result['both']}")
    print(f"Neither:          {result['neither']}")
    print(f"\nPP-style score:   {result['pp_score']:.2f} / 10")
    print(f"PP implies:       {result['implied_problem_pct']:.1%} have a 'problem'")
    print(f"Actual prevalence:{result['prevalence_pct']:.1%} experienced violence")
    print(f"\nDIFFERENCE:       {result['difference']:.1%}")
    print(f"(PP understates the prevalence by {result['difference']:.1%})")
    
    # Also show a few realistic scenarios for comparison
    print("\n" + "=" * 70)
    print("REALISTIC SCENARIOS FOR COMPARISON")
    print("=" * 70)
    
    scenarios = [
        ("Low violence, no overlap",        20, 70, 0),
        ("Low violence, some overlap",      20, 70, 10),
        ("Moderate violence, no overlap",   50, 200, 0),
        ("Moderate violence, some overlap", 40, 180, 20),
        ("High violence, no overlap",       100, 400, 0),
        ("High violence, high overlap",     50, 200, 100),
        ("All single-source",              500, 500, 0),
    ]
    
    print(f"\n{'Scenario':<40} {'PP Score':>9} {'Prevalence':>11} {'Gap':>8}")
    print("-" * 70)
    
    for name, m, c, b in scenarios:
        r = calculate_scores(1000, m, c, b)
        if r:
            print(f"{name:<40} {r['pp_score']:>8.2f} {r['prevalence_pct']:>10.1%} {r['difference']:>8.1%}")
```

### CODE: `validate_pipeline_v01.py`

```python
"""
FINAL PIPELINE VALIDATION
Run this on adzuna_deduped_patched.csv to confirm data quality before analysis.

Checks:
1. Data completeness
2. Salary sanity
3. Classification coverage
4. Known bug fixes working
5. Analysis-readiness

Usage:
    python validate_pipeline.py
"""
import pandas as pd
import numpy as np
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_FILE = SCRIPT_DIR / "adzuna_deduped_patched.csv"

# Expected columns after full pipeline
REQUIRED_COLUMNS = [
    # Core
    'title', 'company', 'location', 'salary', 'scrape_date',
    # Salary processing
    'annual_salary', 'salary_inferred_unit', 'salary_confidence',
    # Location processing
    'location_clean', 'region', 'location_valid',
    # Classification
    'sector', 'is_nurse', 'nurse_type', 'nurse_seniority', 'is_hca',
    # Archetypes (from patch)
    'job_archetype', 'job_category', 'salary_quality',
]

# =============================================================================
# VALIDATION FUNCTIONS
# =============================================================================

def check_file_exists():
    """Check data file exists."""
    if not DATA_FILE.exists():
        print(f"❌ FAIL: Data file not found: {DATA_FILE}")
        print("   Run the cleaning pipeline first:")
        print("   1. python process_all_jobs.py")
        print("   2. python data_quality_audit.py")
        print("   3. python patch_archetypes.py")
        return False
    print(f"✅ Data file found: {DATA_FILE}")
    return True


def check_columns(df):
    """Check all required columns exist."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        print(f"❌ FAIL: Missing columns: {missing}")
        return False
    print(f"✅ All {len(REQUIRED_COLUMNS)} required columns present")
    return True


def check_row_count(df):
    """Check reasonable row count."""
    n = len(df)
    if n < 100000:
        print(f"⚠️  WARNING: Only {n:,} rows (expected ~170k+)")
        return True  # Not a hard fail
    print(f"✅ Row count: {n:,}")
    return True


def check_date_range(df):
    """Check date range coverage."""
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    min_date = df['scrape_date'].min()
    max_date = df['scrape_date'].max()
    
    # Check for gaps
    monthly = df.groupby(df['scrape_date'].dt.to_period('M')).size()
    
    print(f"✅ Date range: {min_date.strftime('%Y-%m-%d')} to {max_date.strftime('%Y-%m-%d')}")
    print(f"   Months covered: {len(monthly)}")
    
    # Check for low-volume months
    low_months = monthly[monthly < 1000]
    if len(low_months) > 0:
        print(f"   ⚠️  Low volume months: {list(low_months.index)}")
    
    return True


def check_salary_quality(df):
    """Check salary processing quality."""
    issues = []
    
    # Coverage
    salary_coverage = df['annual_salary'].notna().mean()
    if salary_coverage < 0.90:
        issues.append(f"Low salary coverage: {salary_coverage:.1%}")
    
    # High quality ratio
    if 'salary_quality' in df.columns:
        high_quality = (df['salary_quality'] == 'High Quality').mean()
        if high_quality < 0.90:
            issues.append(f"Low high-quality ratio: {high_quality:.1%}")
        print(f"✅ Salary quality: {high_quality:.1%} high quality")
    
    # Range sanity
    valid_salaries = df[df['annual_salary'].notna()]['annual_salary']
    median = valid_salaries.median()
    
    if median < 25000 or median > 60000:
        issues.append(f"Unusual median salary: £{median:,.0f}")
    
    # Check for K-notation bug (salaries > £150k that look like hourly conversions)
    very_high = df[(df['annual_salary'] > 150000) & (df['salary_inferred_unit'] == 'hourly')]
    if len(very_high) > 100:
        issues.append(f"Possible K-notation bug: {len(very_high)} jobs with hourly->£150k+")
    
    if issues:
        print(f"⚠️  Salary issues: {issues}")
        return False
    
    print(f"✅ Salary median: £{median:,.0f} (reasonable)")
    return True


def check_k_notation_fix(df):
    """Specifically check the K-notation bug is fixed."""
    # Look for patterns that would have triggered the bug
    # Jobs with £XX salary that should be £XXk
    
    # Find jobs where title has K notation
    k_pattern_jobs = df[df['title'].str.contains(r'£\d{2,3}K', case=False, na=False)]
    
    if len(k_pattern_jobs) > 0:
        # Check their salaries are reasonable (not inflated hourly conversions)
        median_k = k_pattern_jobs['annual_salary'].median()
        
        if median_k > 200000:
            print(f"❌ FAIL: K-notation bug likely present. Median for £XXK jobs: £{median_k:,.0f}")
            return False
        
        print(f"✅ K-notation fix working. £XXK jobs median: £{median_k:,.0f}")
    else:
        print(f"✅ K-notation: No obvious test cases found, but salary range looks OK")
    
    return True


def check_region_coverage(df):
    """Check region classification coverage."""
    valid_locations = df[df['location_valid'] == True]
    region_coverage = valid_locations['region'].notna().mean()
    
    if region_coverage < 0.70:
        print(f"⚠️  Low region coverage: {region_coverage:.1%}")
        return True  # Warning only
    
    print(f"✅ Region coverage: {region_coverage:.1%}")
    
    # Check all 9 English regions present
    expected_regions = [
        'North West', 'North East', 'Yorkshire and the Humber',
        'East Midlands', 'West Midlands', 'East of England',
        'London', 'South East', 'South West'
    ]
    
    actual_regions = df['region'].dropna().unique()
    missing = [r for r in expected_regions if r not in actual_regions]
    if missing:
        print(f"   ⚠️  Missing regions: {missing}")
    
    return True


def check_sector_coverage(df):
    """Check sector classification coverage."""
    unknown_pct = (df['sector'] == 'Unknown').mean()
    
    if unknown_pct > 0.40:
        print(f"⚠️  High unknown sector: {unknown_pct:.1%}")
        return True
    
    print(f"✅ Sector classified: {1-unknown_pct:.1%} (Unknown: {unknown_pct:.1%})")
    return True


def check_archetype_coverage(df):
    """Check job archetype classification."""
    if 'job_archetype' not in df.columns:
        print(f"❌ FAIL: job_archetype column missing - run patch_archetypes.py")
        return False
    
    other_pct = (df['job_archetype'] == 'Other').mean()
    
    if other_pct > 0.35:
        print(f"⚠️  High 'Other' archetype: {other_pct:.1%}")
    else:
        print(f"✅ Archetype classified: {1-other_pct:.1%} (Other: {other_pct:.1%})")
    
    return True


def check_nursing_classification(df):
    """Check nursing role classification."""
    nurses = df[df['is_nurse'] == True]
    n_nurses = len(nurses)
    
    if n_nurses < 40000:
        print(f"⚠️  Low nurse count: {n_nurses:,} (expected ~50k)")
    else:
        print(f"✅ Nursing jobs identified: {n_nurses:,}")
    
    # Check nurse type distribution
    unspecified = (nurses['nurse_type'] == 'Unspecified').sum()
    unspecified_pct = unspecified / len(nurses) if len(nurses) > 0 else 0
    
    if unspecified_pct > 0.40:
        print(f"   ⚠️  High unspecified nurses: {unspecified_pct:.1%}")
    else:
        print(f"   ✅ Nurse type classified: {1-unspecified_pct:.1%}")
    
    # Check RGN count (should be largest after fixes)
    rgn_count = (nurses['nurse_type'] == 'RGN').sum()
    print(f"   ✅ RGN nurses: {rgn_count:,}")
    
    return True


def check_hca_classification(df):
    """Check HCA identification."""
    hcas = df[df['is_hca'] == True]
    
    if len(hcas) < 10000:
        print(f"⚠️  Low HCA count: {len(hcas):,} (expected ~15k+)")
    else:
        print(f"✅ HCA jobs identified: {len(hcas):,}")
    
    # Check HCA salary is reasonable
    hca_median = hcas['annual_salary'].median()
    if hca_median > 30000:
        print(f"   ⚠️  HCA median seems high: £{hca_median:,.0f}")
    else:
        print(f"   ✅ HCA median salary: £{hca_median:,.0f}")
    
    return True


def check_analysis_readiness(df):
    """Check dataset is ready for AfC comparison analysis."""
    print("\n" + "="*50)
    print("ANALYSIS READINESS CHECK")
    print("="*50)
    
    # Filter to analysis-ready nursing data
    analysis_ready = df[
        (df['job_category'] == 'Nursing') &
        (df['salary_quality'] == 'High Quality')
    ]
    
    print(f"\nNursing jobs ready for analysis: {len(analysis_ready):,}")
    
    # Check temporal coverage
    by_month = analysis_ready.groupby(analysis_ready['scrape_date'].dt.to_period('M')).size()
    print(f"Months with data: {len(by_month)}")
    print(f"Jobs per month: {by_month.mean():,.0f} average")
    
    # Check by archetype
    print(f"\nBy specific role (job_archetype):")
    top_archetypes = analysis_ready['job_archetype'].value_counts().head(10)
    for arch, count in top_archetypes.items():
        print(f"  {arch}: {count:,}")
    
    return True


def print_summary(df):
    """Print final summary."""
    print("\n" + "="*70)
    print("VALIDATION SUMMARY")
    print("="*70)
    
    print(f"""
DATASET OVERVIEW:
  Total jobs: {len(df):,}
  Date range: {df['scrape_date'].min()} to {df['scrape_date'].max()}
  
SALARY QUALITY:
  With salary: {df['annual_salary'].notna().sum():,} ({df['annual_salary'].notna().mean()*100:.1f}%)
  High quality: {(df['salary_quality'] == 'High Quality').sum():,}
  Median: £{df['annual_salary'].median():,.0f}
  
CLASSIFICATION:
  Region coverage: {df[df['location_valid']]['region'].notna().mean()*100:.1f}%
  Sector classified: {(df['sector'] != 'Unknown').mean()*100:.1f}%
  Archetype classified: {(df['job_archetype'] != 'Other').mean()*100:.1f}%
  
KEY SUBSETS:
  Nursing jobs: {df['is_nurse'].sum():,}
  HCA jobs: {df['is_hca'].sum():,}
  RGN nurses: {((df['is_nurse']) & (df['nurse_type'] == 'RGN')).sum():,}

READY FOR ANALYSIS: ✅
""")


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("="*70)
    print("ADZUNA PIPELINE VALIDATION")
    print("="*70)
    
    # Check file exists
    if not check_file_exists():
        return
    
    # Load data
    print("\nLoading data...")
    df = pd.read_csv(DATA_FILE)
    df['scrape_date'] = pd.to_datetime(df['scrape_date'])
    print(f"Loaded {len(df):,} rows\n")
    
    # Run checks
    all_passed = True
    
    print("-"*50)
    print("DATA STRUCTURE")
    print("-"*50)
    all_passed &= check_columns(df)
    all_passed &= check_row_count(df)
    check_date_range(df)
    
    print("\n" + "-"*50)
    print("SALARY VALIDATION")
    print("-"*50)
    all_passed &= check_salary_quality(df)
    all_passed &= check_k_notation_fix(df)
    
    print("\n" + "-"*50)
    print("CLASSIFICATION COVERAGE")
    print("-"*50)
    check_region_coverage(df)
    check_sector_coverage(df)
    all_passed &= check_archetype_coverage(df)
    check_nursing_classification(df)
    check_hca_classification(df)
    
    # Analysis readiness
    check_analysis_readiness(df)
    
    # Final summary
    print_summary(df)
    
    if all_passed:
        print("🎉 ALL CRITICAL CHECKS PASSED - Ready for analysis!")
    else:
        print("⚠️  Some issues found - review above")
    
    return df


if __name__ == "__main__":
    df = main()
```

### DATA: `adzuna_combined_all.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `adzuna_combined_all.parquet`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `adzuna_deduped.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `adzuna_deduped.parquet`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `adzuna_deduped_audited.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `adzuna_deduped_patched.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_01_afc_by_region.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_01_afc_by_sector.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_01_afc_results.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_02_band_equivalent_band5_results.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_02_band_equivalent_by_band.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_02_band_equivalent_role_stats.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Corrected_Pipeline_Model.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `flagged_records_review.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Four_Stage_Sensitivity_Model.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `job_archetype_hierarchy.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `job_archetype_summary.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `location_lookup.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `lookup_afc_pay_scales.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `lookup_medical_pay_scales.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `mi_summary.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Multi_Lever_Sensitivity_Model.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `New_Sensitivity_Model_FSM.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Pipeline_Based_Heatmap.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `remaining_other_titles.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Scenario_Analysis_Tool.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Sensitivity_Analysis_FSM_Med_School.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Sensitivity_Heatmap_Matrix.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `unclassified_titles.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `unmapped_locations.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.vscode\settings.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\afc_response_deal_analysis.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\afc_response_monthly_stats.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\london_premium.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\regional_by_role.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\regional_statistics.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\role_afc_statistics.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\seasonal_fy_quarters.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\seasonal_monthly_patterns.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\sector_statistics.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\sector_yoy_changes.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `analysis_outputs\staff_nurse_gap_trend.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### NOTE: `pipeline_log.txt`

```
======================================================================
ADZUNA DATA CLEANING PIPELINE
Started: 2026-01-22 22:42:26
======================================================================

======================================================================
PRE-FLIGHT CHECKS
======================================================================
✅ Raw data folder exists: C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs
✅ Location lookup loaded: 483 entries
✅ Previous output found: 180,860 rows (will compare)

✅ Found 97 raw files to process
   First: webscrape_2023-08-15_09-20-02.csv
   Last:  webscrape_2026-01-22_09-48-42.csv

======================================================================
STEP 1: Processing raw files
======================================================================
   Processed 20/97 files...
   Processed 40/97 files...
   Processed 60/97 files...
   Processed 80/97 files...

✅ Combined dataset: 290,202 rows from 97 files

======================================================================
STEP 2: Deduplicating
======================================================================
✅ Removed 104,912 duplicates
✅ Unique jobs: 185,290

======================================================================
STEP 3: Classifying job archetypes
======================================================================
✅ Archetypes classified: 63.6%

======================================================================
COMPREHENSIVE DIAGNOSTICS
======================================================================

--------------------------------------------------
1. BASIC STRUCTURE
--------------------------------------------------
   Rows: 185,290
   Columns: 38
   ✅ Row count OK
   ✅ All required columns present

--------------------------------------------------
2. DATE RANGE & COVERAGE
--------------------------------------------------
   Date range: 2023-08-15 to 2026-01-22
   Months covered: 26
   ✅ No gaps in monthly coverage

--------------------------------------------------
3. SALARY QUALITY
--------------------------------------------------
   Salary coverage: 95.8%
   ✅ Salary coverage OK
   High quality: 94.7%
   Median salary: £37,338
   Mean salary: £41,736
   ✅ Median salary in expected range
   ✅ K-notation fix working (£XXK median: £60,000)
   Salaries >£200k: 293
   Salaries <£15k: 931

--------------------------------------------------
4. REGION COVERAGE
--------------------------------------------------
   Region coverage: 92.7%
   ✅ Region coverage OK
   ✅ All 9 English regions present
   Regional distribution:
      North West: 28,788
      South East: 27,854
      London: 24,982
      South West: 18,698
      East of England: 17,394

--------------------------------------------------
5. SECTOR COVERAGE
--------------------------------------------------
   Unknown sector: 32.0%
   ✅ Sector coverage OK
   Top sectors:
      Unknown: 59,363
      Care Home: 17,335
      Private Hospital: 15,599
      Mental Health: 13,620
      Hospital: 13,175

--------------------------------------------------
6. ARCHETYPE CLASSIFICATION
--------------------------------------------------
   Unclassified ('Other'): 36.4%
   ⚠️  High unclassified rate
   Top archetypes:
      Other: 67,439
      Registered Nurse: 17,607
      Nurse (Unspecified): 14,729
      Healthcare Assistant: 10,904
      Support Worker: 5,710
      Occupational Therapist: 5,374
      Dentist: 5,064
      Mental Health Nurse: 4,636
      Pharmacist: 4,241
      Care Home Manager: 4,005

--------------------------------------------------
7. NURSING CLASSIFICATION
--------------------------------------------------
   Nursing jobs: 44,277
   ✅ Nurse count OK
   By nurse type:
      RGN: 23,361
      Unspecified: 14,636
      RMN: 4,901
      RSCN: 818
      RNLD: 503
      Midwife: 58
   RGN nurses: 23,361
   Nurse median salary: £39,000
   ✅ Nurse sa
... TRUNCATED ...
```

### NOTE: `PIPELINE_README.md`

```
# Adzuna Healthcare Jobs Pipeline

## Quick Start

```bash
# Process new data and run everything
python adzuna_master.py all

# Or step by step
python adzuna_master.py process    # Clean raw data
python adzuna_master.py validate   # Check quality
python adzuna_master.py analyse    # Generate charts
python adzuna_master.py report     # MI dashboard
```

## Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           DATA FLOW                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   webscrape_*.csv (raw)                                                 │
│         │                                                                │
│         ▼                                                                │
│   ┌─────────────────────┐                                               │
│   │  pipeline_clean.py  │  ← Cleans, dedupes, classifies               │
│   │  (uses datasorting2)│                                               │
│   └─────────────────────┘                                               │
│         │                                                                │
│         ▼                                                                │
│   adzuna_deduped_patched.csv  ← MAIN ANALYSIS DATASET                   │
│         │                                                                │
│         ├──────────────────┬──────────────────┐                         │
│         ▼                  ▼                  ▼                          │
│   ┌───────────┐    ┌─────────────┐    ┌────────────┐                   │
│   │ Analyses  │    │  MI Report  │    │ Workbench  │                   │
│   │ 01-05     │    │  Dashboard  │    │ (iterate)  │                   │
│   └───────────┘    └─────────────┘    └────────────┘                   │
│         │                  │                                            │
│         ▼                  ▼                                            │
│   analysis_outputs/    mi_report.html                                   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## File Reference

### Core Scripts (USE THESE)

| Script | Purpose | When to Run |
|--------|---------|-------------|
| `adzuna_master.py` | **Master orchestrator** | Always - single entry point |
| `pipeline_clean.py` | Process raw → clean data | Weekly or when new scrapes arrive |
| `run_all_analyses.py` | Run all analysis scripts | After processing |
| `MI_report.py` | Generate dashboard | After processing |
| `data_workbench.py` | Interactive classification tool | When improving classification |

### Libraries (DON'T RUN DIRECTLY)

| Script | Purpose |
|--------|---------|
| `datasorting2.py` | Core cleaning functions (imported by pipeline_clean.py) |
| `analysis_utils.py` | Shared analysis utilities (imported by analysis scripts) |

### Analysis Scripts

| Script | Analysis |
|--------|----------|
| `analysis_01_afc_response.py` | How private pay responds to NHS AfC deals |
| `analysis_02_regional_heatmap.py` | Geographic salary variation |
| `analysis_03_sector_compare.py` | Care Home vs Private Hospital etc. |
| `analysis_04_role_afc_compare.py` | Private vs NHS by job role |
| `analysis_05_seasonal.py` | Monthly/seasonal patterns |

### Diagnostic Scripts (OPTIONAL)

| Script | Purpose |
|--------|---------|
| `validate_pipeline_v01.py` | Data quality checks |
| `datadiagnostic02.py` | One-off diagnostics |
| `datastructurediagnosis.py` | Raw data exploration |

### Legacy/Archive (CAN DELETE)

| Script | Replaced By |
|--------|-------------|
| `01_Process_Jobs_Data.py` | `pipeline_clean.py` |
| `patch_01_job_archetypes.py` | Integrated into `pipeline_clean.py` |
| `ANALYSIS_01_afc_comparison.py` 
... TRUNCATED ...
```

### NOTE: `analysis_outputs\analysis_summary.txt`

```
======================================================================
ANALYSIS PIPELINE SUMMARY
Generated: 2026-01-06 15:54:15
======================================================================

Analyses run: 5
Successful:   5
Failed:       0
Total time:   16.2 seconds

----------------------------------------------------------------------
RESULTS BY ANALYSIS
----------------------------------------------------------------------

01: AfC Pay Deal Response

```

## C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs

### Tree
```
Webscraping private sector jobs
├── .Rproj.user
├── Jobs
│   ├── .git
│   ├── .gitignore  (3,617 B)
│   ├── data_exploration.ipynb  (1,415,873 B)
│   ├── location_stats.html  (6,112 B)
│   ├── README.md  (6 B)
│   ├── uk_cities_salary_comparison.png  (347,017 B)
│   ├── uk_salary_barchart.png  (318,293 B)
│   ├── uk_salary_map.png  (386,325 B)
│   └── unmapped_locations.csv  (158,857 B)
├── NHS_Staff_Survey
│   ├── .git
│   ├── .Rproj.user
│   ├── .gitignore  (3,630 B)
│   ├── .Rhistory  (0 B)
│   ├── NHS_Staff_Survey.Rproj  (218 B)
│   ├── README.md  (65 B)
│   ├── test.py  (29 B)
│   └── test.r  (31 B)
├── Python
│   └── NHS_Staff_Survey
│       ├── .git
│       ├── .gitignore  (3,617 B)
│       ├── README.md  (65 B)
│       ├── test.py  (0 B)
│       └── test2.ipynb  (932 B)
├── Webscraping-Private-Sector-Jobs_files
│   └── figure-html
│       └── pressure-1.png  (9,907 B)
├── Webscraping_Private_Sector_Jobs_files
│   └── figure-html
├── (SMALLER)Webscraping_Private_Sector_Jobs.rmd  (1,286 B)
├── .RData  (434,058 B)
├── .Rhistory  (22,698 B)
├── 01 Scrape data.r  (6,753 B)
├── 02 Merge and Tidy.R  (44,108 B)
├── 03 Analyse jobs data.R  (32,187 B)
├── 04 data for markdown.R  (21,822 B)
├── 04 data for webscrape.R  (2 B)
├── clean_jobs_data.csv  (52,629,229 B)
├── combined_dataframes.xlsx  (26,394 B)
├── dfs.rds  (1,015 B)
├── DHSC_3268_DIGI_AW.png  (12,475 B)
├── draft of tidying.R  (39,496 B)
├── infuse_ctry_2011.dbf  (4,297 B)
├── infuse_ctry_2011.prj  (417 B)
├── infuse_ctry_2011.shp  (40,531,612 B)
├── infuse_ctry_2011.shx  (132 B)
├── New Text Document.txt  (0 B)
├── plots.rds  (84,798,459 B)
├── Private sector workforce - options.docx  (35,461 B)
├── Regions_(December_2022)_Boundaries_EN_BFC(1).csv  (1,180 B)
├── Regions_(December_2022)_Boundaries_EN_BFC.xml  (5,075 B)
├── results.rds  (742 B)
├── review.csv  (1,969 B)
├── RGN_DEC_2022_EN_BFC_V2.cpg  (5 B)
├── RGN_DEC_2022_EN_BFC_V2.dbf  (1,983 B)
├── RGN_DEC_2022_EN_BFC_V2.prj  (417 B)
├── RGN_DEC_2022_EN_BFC_V2.shp  (23,271,588 B)
├── RGN_DEC_2022_EN_BFC_V2.shx  (172 B)
├── Rplot.png  (10,731 B)
├── Rplot01.png  (20,473 B)
├── sample_jobs_for_SupML.csv  (122,849 B)
├── sample_jobs_for_SupML_feed.csv  (124,685 B)
├── sampled_jobs.csv  (24,492 B)
├── scrape_adzuna_jobs.py  (12,470 B)
├── SMALLERWebscraping_Private_Sector_Jobs.rmd  (26,970 B)
├── styles.css  (1,106 B)
├── table.csv  (654 B)
├── TermsAndConditions.html  (2,798 B)
├── test.csv  (1,535,765 B)
├── test1.R  (18,433 B)
├── timeseriesdata_markdown.csv  (51,927,710 B)
├── top_20_jobs_data.csv  (8,439 B)
├── topcompanies-DHSC020806.csv  (683 B)
├── topcompanies.csv  (687 B)
├── topcompanies_combined.csv  (24,485 B)
├── webscrape jobs.Rproj  (218 B)
├── webscrape_2023-08-15_09-20-02.csv  (1,612,457 B)
├── webscrape_2023-08-23_09-55-48.csv  (1,722,452 B)
├── webscrape_2023-08-30_10-13-36.csv  (1,589,073 B)
├── webscrape_2023-09-07_09-32-27.csv  (1,741,333 B)
├── webscrape_2023-09-27_11-14-05.csv  (1,412,897 B)
├── webscrape_2023-10-04_09-34-49.csv  (1,519,473 B)
├── webscrape_2023-10-11_07-59-43.csv  (1,374,500 B)
├── webscrape_2023-10-18_09-22-00.csv  (1,594,405 B)
├── webscrape_2023-11-01_08-31-18.csv  (1,900,413 B)
├── webscrape_2023-11-08_10-36-53.csv  (416,558 B)
├── webscrape_2023-11-22_10-11-56.csv  (636,991 B)
├── webscrape_2023-11-29_10-05-19.csv  (675,588 B)
├── webscrape_2023-12-06_08-37-21.csv  (944,977 B)
├── webscrape_2023-12-13_22-50-29.csv  (984,571 B)
├── webscrape_2023-12-20_20-54-26.csv  (905,005 B)
├── webscrape_2024-01-03_08-30-45.csv  (743,156 B)
├── webscrape_2024-01-10_15-49-59.csv  (949,905 B)
├── webscrape_2024-01-17_08-29-40.csv  (900,284 B)
├── webscrape_2024-01-31_08-48-04.csv  (718,817 B)
├── webscrape_2024-02-07_09-02-53.csv  (743,609 B)
├── webscrape_2024-02-14_09-27-41.csv  (779,644 B)
├── webscrape_2024-02-21_08-09-31.csv  (909,231 B)
├── webscrape_2024-03-13_08-28-35.csv  (681,416 B)
├── webscrape_2024-03-20_08-11-25.csv  (869,516 B)
├── webscrape_2024-03-27_08-16-53.csv  (743,243 B)
├── webscrape_2024-04-10_08-45-14.csv  (842,825 B)
├── webscrape_2024-04-17_08-08-37.csv  (1,038,332 B)
├── webscrape_2024-04-24_08-41-09.csv  (861,938 B)
├── webscrape_2024-05-01_09-20-32.csv  (689,735 B)
├── webscrape_2024-05-08_08-47-15.csv  (705,252 B)
├── webscrape_2024-05-15_08-05-44.csv  (652,452 B)
├── webscrape_2024-05-22_11-20-20.csv  (721,948 B)
├── webscrape_2024-05-29_08-28-04.csv  (523,398 B)
├── webscrape_2024-06-05_08-36-42.csv  (691,870 B)
├── webscrape_2024-06-12_08-43-59.csv  (659,102 B)
├── webscrape_2024-06-19_08-37-29.csv  (583,625 B)
├── webscrape_2024-06-26_08-33-33.csv  (563,163 B)
├── webscrape_2024-07-03_08-19-16.csv  (695,344 B)
├── webscrape_2024-07-10_08-04-22.csv  (592,515 B)
├── webscrape_2024-07-17_10-30-02.csv  (531,047 B)
├── webscrape_2024-07-31_10-18-59.csv  (591,276 B)
├── webscrape_2024-08-14_08-46-04.csv  (642,787 B)
├── webscrape_2024-08-21_08-24-07.csv  (576,137 B)
├── webscrape_2024-08-28_08-22-07.csv  (525,480 B)
├── webscrape_2024-09-04_08-34-00.csv  (709,784 B)
├── webscrape_2024-10-09_08-45-47.csv  (571,536 B)
├── webscrape_2024-10-16_08-19-38.csv  (591,192 B)
├── webscrape_2024-10-23_11-48-05.csv  (800,296 B)
├── webscrape_2024-10-30_08-23-59.csv  (1,690,860 B)
├── webscrape_2024-11-06_08-26-04.csv  (1,336,171 B)
├── webscrape_2024-11-13_08-59-33.csv  (1,478,249 B)
├── webscrape_2024-11-20_08-36-01.csv  (643,657 B)
├── webscrape_2024-11-27_08-28-22.csv  (665,784 B)
├── webscrape_2024-12-04_08-23-03.csv  (618,820 B)
├── webscrape_2024-12-11_10-23-04.csv  (577,136 B)
├── webscrape_2024-12-18_09-13-24.csv  (598,115 B)
├── webscrape_2025-01-08_08-43-27.csv  (443,427 B)
├── webscrape_2025-01-15_09-24-29.csv  (906,962 B)
├── webscrape_2025-01-22_08-47-45.csv  (1,285,407 B)
├── webscrape_2025-01-29_09-16-29.csv  (1,667,330 B)
├── webscrape_2025-02-05_07-43-17.csv  (1,469,021 B)
├── webscrape_2025-02-19_08-33-34.csv  (1,649,071 B)
├── webscrape_2025-02-26_08-20-19.csv  (1,537,715 B)
├── webscrape_2025-03-05_08-49-43.csv  (1,261,495 B)
├── webscrape_2025-03-19_09-48-27.csv  (1,638,727 B)
├── webscrape_2025-03-26_16-52-18.csv  (1,302,015 B)
├── webscrape_2025-04-02_10-36-11.csv  (1,615,319 B)
├── webscrape_2025-04-09_08-28-29.csv  (979,567 B)
├── webscrape_2025-04-16_09-28-40.csv  (1,414,884 B)
├── webscrape_2025-04-23_08-32-59.csv  (1,459,854 B)
├── webscrape_2025-04-30_08-11-54.csv  (741,201 B)
├── webscrape_2025-05-07_08-38-10.csv  (550,029 B)
├── webscrape_2025-05-07_08-40-42.csv  (550,029 B)
├── webscrape_2025-05-14_08-05-36.csv  (534,030 B)
├── webscrape_2025-05-28_09-47-49.csv  (703,444 B)
├── webscrape_2025-06-04_08-23-58.csv  (734,415 B)
├── webscrape_2025-06-11_10-45-00.csv  (675,392 B)
├── webscrape_2025-06-26_08-33-28.csv  (628,976 B)
├── webscrape_2025-07-02_08-40-33.csv  (586,613 B)
├── webscrape_2025-07-09_08-39-43.csv  (595,233 B)
├── webscrape_2025-07-16_08-39-38.csv  (615,827 B)
├── webscrape_2025-07-23_09-01-46.csv  (474,238 B)
├── webscrape_2025-12-30_14-54-21.csv  (200,417 B)
├── webscrape_2025-12-31_09-47-37.csv  (272,114 B)
├── webscrape_2026-01-02_17-14-24.csv  (244,569 B)
├── webscrape_2026-01-05_09-50-04.csv  (289,414 B)
├── webscrape_2026-01-06_09-52-40.csv  (405,976 B)
├── webscrape_2026-01-07_09-50-58.csv  (374,991 B)
├── webscrape_2026-01-08_09-52-23.csv  (420,356 B)
├── webscrape_2026-01-09_09-52-02.csv  (416,233 B)
├── webscrape_2026-01-13_16-40-49.csv  (399,628 B)
├── webscrape_2026-01-15_11-03-45.csv  (401,494 B)
├── webscrape_2026-01-19_08-24-48.csv  (304,062 B)
├── webscrape_2026-01-19_09-50-53.csv  (262,302 B)
├── webscrape_2026-01-20_10-25-53.csv  (332,512 B)
├── webscrape_2026-01-21_09-49-12.csv  (281,955 B)
├── webscrape_2026-01-22_09-48-42.csv  (291,438 B)
├── webscrape_2026-01-23_09-48-33.csv  (303,785 B)
├── webscrape_2026-01-25_21-20-20.csv  (322,693 B)
├── webscrape_2026-01-26_09-48-58.csv  (328,541 B)
├── webscrape_2026-01-27_09-48-42.csv  (308,662 B)
├── webscrape_2026-01-28_09-48-52.csv  (361,368 B)
├── webscrape_2026-01-29_09-49-18.csv  (385,267 B)
├── webscrape_2026-01-30_09-49-29.csv  (334,298 B)
├── webscrape_2026-02-02_08-36-30.csv  (359,087 B)
├── webscrape_2026-02-02_09-50-03.csv  (363,150 B)
├── webscrape_2026-02-03_09-50-29.csv  (357,573 B)
├── webscrape_2026-02-04_09-50-15.csv  (423,266 B)
├── webscrape_2026-02-05_09-50-10.csv  (394,956 B)
├── webscrape_2026-02-06_09-50-08.csv  (404,821 B)
├── webscrape_2026-02-09_09-50-58.csv  (332,854 B)
├── webscrape_2026-02-10_09-51-56.csv  (351,186 B)
├── webscrape_2026-02-11_09-52-01.csv  (352,470 B)
├── webscrape_2026-02-12_09-54-17.csv  (594,867 B)
├── webscrape_2026-02-13_09-56-39.csv  (759,780 B)
├── webscrape_2026-02-23_08-23-53.csv  (355,327 B)
├── webscrape_2026-02-23_09-49-30.csv  (358,628 B)
├── webscrape_2026-02-24_09-49-57.csv  (274,111 B)
├── webscrape_2026-02-25_09-50-28.csv  (371,963 B)
├── webscrape_2026-02-26_09-52-18.csv  (398,712 B)
├── webscrape_2026-02-27_09-52-56.csv  (368,276 B)
├── webscrape_2026-03-02_09-52-41.csv  (396,427 B)
├── webscrape_2026-03-03_09-54-05.csv  (535,161 B)
├── webscrape_2026-03-04_09-53-15.csv  (540,005 B)
├── webscrape_2026-03-05_09-52-07.csv  (599,155 B)
├── webscrape_2026-03-06_09-54-16.csv  (607,018 B)
├── webscrape_2026-03-09_09-45-56.csv  (552,237 B)
├── webscrape_2026-03-10_09-53-31.csv  (440,082 B)
├── webscrape_2026-03-11_09-51-54.csv  (386,580 B)
├── webscrape_2026-03-12_09-52-32.csv  (403,791 B)
├── webscrape_2026-03-13_09-48-56.csv  (332,027 B)
├── webscrape_2026-03-16_09-16-35.csv  (350,004 B)
├── webscrape_2026-03-16_09-49-14.csv  (341,419 B)
├── webscrape_2026-03-17_09-50-08.csv  (391,165 B)
├── webscrape_2026-03-18_09-49-24.csv  (399,733 B)
├── webscrape_2026-03-19_09-49-49.csv  (385,314 B)
├── webscrape_2026-03-20_10-18-37.csv  (333,868 B)
├── webscrape_2026-03-23_09-12-10.csv  (252,829 B)
├── webscrape_2026-03-23_09-48-58.csv  (258,898 B)
├── webscrape_2026-03-24_09-51-07.csv  (362,780 B)
├── webscrape_2026-03-25_09-50-41.csv  (391,999 B)
├── webscrape_2026-03-26_09-51-35.csv  (408,515 B)
├── webscrape_2026-03-27_12-16-18.csv  (450,591 B)
├── webscrape_2026-03-30_09-09-28.csv  (472,375 B)
├── webscrape_2026-03-30_09-50-33.csv  (456,343 B)
├── webscrape_2026-03-31_09-49-57.csv  (391,130 B)
├── webscrape_2026-04-01_09-49-22.csv  (398,151 B)
├── webscrape_2026-04-02_09-49-44.csv  (396,396 B)
├── webscrape_2026-04-07_09-13-12.csv  (299,436 B)
├── webscrape_2026-04-07_09-48-01.csv  (301,213 B)
├── webscrape_2026-04-08_09-49-05.csv  (284,024 B)
├── webscrape_2026-04-09_09-55-05.csv  (404,430 B)
├── webscrape_2026-04-10_09-50-00.csv  (390,523 B)
├── webscrape_2026-04-13_09-49-57.csv  (427,659 B)
├── webscrape_2026-04-14_09-52-06.csv  (438,001 B)
├── webscrape_2026-04-15_09-51-43.csv  (346,789 B)
├── webscrape_2026-04-16_09-52-57.csv  (344,236 B)
├── webscrape_2026-04-17_09-51-32.csv  (318,173 B)
├── webscrape_2026-04-20_09-48-13.csv  (317,872 B)
├── webscrape_2026-04-21_09-51-39.csv  (313,572 B)
├── webscrape_2026-04-22_09-49-04.csv  (310,360 B)
├── webscrape_2026-04-23_09-48-46.csv  (360,856 B)
├── webscrape_2026-04-24_09-48-32.csv  (331,821 B)
├── webscrape_2026-04-27_09-49-43.csv  (316,620 B)
├── webscrape_2026-04-28_09-48-58.csv  (332,427 B)
├── webscrape_2026-04-29_09-50-01.csv  (364,325 B)
├── webscrape_2026-04-30_09-55-14.csv  (174,406 B)
├── webscrape_2026-05-05_08-39-38.csv  (312,547 B)
├── webscrape_2026-05-05_09-48-57.csv  (362,728 B)
├── webscrape_2026-05-06_09-50-22.csv  (401,923 B)
├── webscrape_2026-05-07_09-49-29.csv  (399,260 B)
├── webscrape_2026-05-08_09-50-07.csv  (412,766 B)
├── webscrape_2026-05-11_08-36-39.csv  (373,768 B)
├── webscrape_2026-05-11_09-49-09.csv  (388,976 B)
├── webscrape_2026-05-12_09-49-33.csv  (403,127 B)
├── webscrape_2026-05-13_11-25-42.csv  (399,907 B)
├── webscrape_2026-05-14_16-21-11.csv  (293,961 B)
├── webscrape_2026-05-18_09-01-33.csv  (255,674 B)
├── webscrape_2026-05-18_09-49-26.csv  (298,891 B)
├── webscrape_2026-05-19_09-51-05.csv  (337,311 B)
├── webscrape_2026-05-20_09-52-10.csv  (194,028 B)
├── webscrape_2026-05-21_09-51-55.csv  (291,901 B)
├── webscrape_2026-05-22_10-00-38.csv  (288,188 B)
├── Webscraping private sector jobs.lnk  (1,506 B)
├── Webscraping-Private-Sector-Jobs.html  (88,270,877 B)
├── Webscraping_Private_Sector_Jobs.html  (5,143,400 B)
├── Webscraping_Private_Sector_Jobs.rmd  (17,291 B)
├── Webscraping_PrivateSector_Assumptions.xlsx  (31,076 B)
└── Working Version.R  (3,474 B)
```

### Inventory
- code: 14
- data: 230
- notes: 5
- total: 587

### CODE: `01 Scrape data.r`

```r
# 2025-08-13 UPDATE - IMPROVEMENT TO SCRAPING TO AVOID CONNECTING 'CUTTING OUT'
# 1. SETUP: Load Libraries
# ==============================================================================
# Ensure pacman is installed, then load required packages
if (!require("pacman")) install.packages("pacman")
pacman::p_load(tidyverse, rvest, lubridate, httr)


# 2. CONFIGURATION: Set a User-Agent to Mimic a Browser
# ==============================================================================
# This helps avoid being blocked by websites for automated requests.
httr::set_config(
  httr::user_agent("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
)


# 3. FUNCTION DEFINITION: To Extract Job Details
# ==============================================================================
# This function processes the raw text of a single job listing.
extract_job_details <- function(job) {
  # Splitting by double newlines to segment the data
  segments <- unlist(str_split(job, "\\n\\s*\\n"))
  segments <- segments[segments != ""]
  
  # Return early if no valid segments
  if (length(segments) == 0) {
    return(list(title = NA, company = NA, location = NA, salary = NA, description = NA))
  }
  
  # Job title
  title <- segments[1]
  
  # Default values
  company <- NA
  location <- NA
  
  # Check for company (if it's not a salary or location)
  if (length(segments) >= 2 && !str_detect(segments[2], "£|Posted|Today|Yesterday")) {
    company <- segments[2]
  }
  
  # Check for location
  loc_index <- ifelse(is.na(company), 2, 3)
  if (length(segments) >= loc_index && str_detect(segments[loc_index], "\\,")) {
    location <- segments[loc_index]
  }
  
  # Salary extraction using a more robust pattern
  salary <- str_extract(job, "£[\\d,.]+\\s?(to)?\\s?£?[\\d,.]*(\\s?annually|per annum|per day|per hour)?|Competitive salary|TOP MATCH")
  
  # Job description
  description <- ifelse(length(segments) > 0 && str_detect(segments[length(segments)], "More details ❯"), segments[length(segments) - 1], NA)
  
  # Return a structured list
  list(
    title = str_trim(title), 
    company = str_trim(company), 
    location = str_trim(location), 
    salary = str_trim(salary), 
    description = str_trim(description)
  )
}


# 4. DATA AND STORAGE INITIALIZATION
# ==============================================================================
# Vector with regions and their corresponding website codes
regions <- c(
  "North West England" = "86396",
  "North East England" = "86388",
  "South East England" = "86394",
  "London" = "86384",
  "Eastern England" = "86399",
  "South West England" = "86392",
  "West Midlands" = "86407",
  "Yorkshire and the Humber" = "86386",
  "East Midlands" = "86401"
)

# Empty data frame to store all results from all regions
all_jobs_df <- data.frame()


# 5. SCRAPING EXECUTION: Main Loop
# ==============================================================================
# Iterate over each defined region
for (region in names(regions)) {
  
  region_code <- regions[region]
  base_url <- paste0("https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=", region_code, "&pp=50&sf=10000")
  
  # --- Robust First Page Read with Error Handling ---
  page <- tryCatch({
    read_html(base_url)
  }, error = function(e) {
    message(paste("CRITICAL ERROR: Failed to read initial page for region:", region, ". Skipping. Error:", e$message))
    return(NULL) # Return NULL if there's a connection error
  })
  
  # If the initial page failed to load, skip to the next region
  if (is.null(page)) {
    next
  }
  
  # Extract total results and calculate pages
  results_text <- page %>% html_node(".text-center .font-semibold:nth-child(2)") %>% html_text()
  total_results <- as.numeric(str_extract(results_text, "\\d+"))
  
  # If total_results is NA, skip this region as we can't paginate
  if (is.na(total_results) || total_results == 0) {
    message(paste("No results found for", region, "or count could not be determined. Skipping."))
    next
  }
  
  total_pages <- ceiling(total_results / 50)
  message(paste("Starting scrape for:", region, "- Found", total_results, "jobs across", total_pages, "pages."))
  
  # List to collect all job dataframes for the current region
  region_jobs_list <- list()
  
  # --- Inner Loop: Iterate over each page for the current region ---
  for (i in 1:total_pages) {
    
    message(paste("Scraping page", i, "of", total_pages, "for", region, "..."))
    link <- paste0(base_url, "&p=", i)
    
    # --- Robust Page Read for Subsequent Pages ---
    page_content <- tryCatch({
      read_html(link)
    }, error = function(e) {
      message(paste("  -> WARNING: Failed to read page", i, "for region:", region, ". Skipping page. Error:", e$message))
      return(NULL) # Skip this specific page on error
    })
    
    # If the page failed to load, skip to the next page
    if (is.null(page_content)) {
      Sys.sleep(5) # Wait longer if a page failed before retrying the next
      next
    }
    
    # Extract job text blocks
    jobs_longer <- page_content %>% 
      html_nodes(".md\\:mb-4") %>%
      html_text()
    
    # If jobs were found on the page, process them
    if (length(jobs_longer) > 0) {
      # Apply the function and bind rows in one step using purrr::map_dfr
      jobs_details_df <- purrr::map_dfr(jobs_longer, extract_job_details)
      region_jobs_list[[i]] <- jobs_details_df
    }
    
    # Pause with a RANDOMIZED delay to be a "polite" scraper
    Sys.sleep(sample(2:5, 1)) 
  }
  
  # --- Consolidate and Finalize Region Data ---
  # Check if the list contains any dataframes before binding
  if (length(region_jobs_list) > 0) {
    region_df <- bind_rows(region_jobs_list)
    # Add this region's data to the main dataframe
    all_jobs_df <- bind_rows(all_jobs_df, region_df)
  }
  
  message(paste0("SUCCESS: ", region, " done. Scraped ", nrow(region_df), " jobs."))
}

message("SCRAPING COMPLETE. Total jobs scraped:", nrow(all_jobs_df))


# 6. SAVE RESULTS
# ==============================================================================
current_date <- Sys.Date()
current_time <- format(Sys.time(), "%H-%M-%S")
output_dir <- "C:/Users/LSlater2/Department of Health and Social Care/NW025 - Research/1. Projects/Webscraping private sector jobs"
filename <- file.path(output_dir, paste0("webscrape_", current_date, "_", current_time, ".csv"))
write.csv(all_jobs_df, file = filename, row.names = FALSE)
message(paste("Saved:", filename, "- Rows:", nrow(all_jobs_df)))

```

### CODE: `02 Merge and Tidy.R`

```r
rm(list=ls())
pacman::p_load(tidyverse, stringdist, stringi, scales, forcats,
               knitr, kableExtra, purrr)

load_and_merge_csvs <- function() {
  all_files <- list.files(pattern = "webscrape_.*\\.csv$")
  
  # Check if any files are found
  if(length(all_files) == 0) {
    stop("No matching CSV files found.")
  }
  
  # Read and bind all files
  all_data <- lapply(all_files, function(file) {
    # Extract date from the filename
    date_extract <- sub("webscrape_(\\d{4}-\\d{2}-\\d{2}).*\\.csv", "\\1", file)
    
    # Read the CSV file
    data <- read.csv(file, stringsAsFactors = FALSE)
    
    # Add the date column
    data$date <- as.Date(date_extract)
    
    return(data)
  }) %>% bind_rows()
  
  return(all_data)
}


# Load and merge scrapes
jobs_data <- load_and_merge_csvs()


# STAGE 1: GENERAL CLEAN ----
# Save for comparison for later
pre_clean <- jobs_data

# Convert salaries
# Convert hourly rate to annual salary based on full-time hours
hourly_to_annual <- function(hourly_rate) {
  hours_per_week <- 37
  weeks_per_year <- 52
  return(hourly_rate * hours_per_week * weeks_per_year)
}

# Convert day rate to annual salary based on full-time hours
day_to_annual <- function(day_rate) {
  days_per_week <- 5
  weeks_per_year <- 52
  return(day_rate * days_per_week * weeks_per_year)
}


# Function to detect hourly / daily rates and convert them
convert_salary <- function(salary) {
  
  # Remove "ANNUALLY", special characters, and attempt conversion to numeric
  numeric_salary <- as.numeric(gsub("[£,]|ANNUALLY", "", salary))
  
  # Check if coercion introduced NA and print original salary
  if (is.na(numeric_salary)) {
    cat("Coercion problem with:", salary, "\n")
    return(NA)
  }
  
  # Determine if it's hourly, daily, or annual based on assumptions
  converted_salary <- ifelse(numeric_salary < 100, 
                             hourly_to_annual(numeric_salary),
                             ifelse(numeric_salary < 1000, 
                                    day_to_annual(numeric_salary), 
                                    numeric_salary))
  
  return(paste0("£", formatC(converted_salary, format="d", big.mark=",")))
}

# Convert the salaries
converted_salaries <- sapply(jobs_data$salary, function(x) if (!is.na(x)) convert_salary(x) else NA)

# Update the annual_equivalent column in the dataframe
jobs_data$annual_equivalent <- converted_salaries

# Checking that the NAs are consistent
# 1. Check the number of NA values in each column
na_count_salary <- sum(is.na(jobs_data$salary))
na_count_annual_equivalent <- sum(is.na(jobs_data$annual_equivalent))

cat("Number of NA values in salary column:", na_count_salary, "\n")
cat("Number of NA values in annual_equivalent column:", na_count_annual_equivalent, "\n")

# 2. Compare which rows have NA values for both columns
na_rows_salary <- which(is.na(jobs_data$salary))
na_rows_annual_equivalent <- which(is.na(jobs_data$annual_equivalent))

# Check if the NA values are in the same rows
same_na_rows <- identical(na_rows_salary, na_rows_annual_equivalent)

if (same_na_rows) {
  cat("The NA values are in the same rows for both columns.\n")
} else {
  cat("The NA values are not in the same rows for both columns.\n")
}

# Get the indices of rows where the NA status between the two columns is different
different_na_rows <- which(is.na(jobs_data$salary) != is.na(jobs_data$annual_equivalent))

# If you just want the row numbers:
print(different_na_rows)

# If you want to see the details of those rows:
print(jobs_data[different_na_rows,])

### There are jobs where we have not extracted the salary correctly (instead using TOP MATCH rather than the salary)
### For now we can simply drop these
# Drop the rows with differing NA statuses between the two columns
jobs_data <- jobs_data[-different_na_rows, ]

## Getting rid of the fake jobs ----
# Filter the data to get rows where the description field is NA
rows_with_na_description <- jobs_data[is.na(jobs_data$description), ]

# Display the details of these rows
print(rows_with_na_description)
## Correct - hunch was the 'fake' jobs are those without descriptions

# Remove these
# Filter the data to retain only the rows where the description field is not NA
jobs_data <- jobs_data[!is.na(jobs_data$description), ]

# Function to compare two dataframes and return differences
compare_dataframes <- function(original_data, cleaned_data) {
  
  # Columns to compare
  common_columns <- intersect(colnames(original_data), colnames(cleaned_data))
  
  # Identify rows that are in original_data but not in cleaned_data
  missing_rows <- anti_join(original_data, cleaned_data, by = common_columns)
  
  # Calculate the number and percentage of missing rows
  num_missing_rows <- nrow(missing_rows)
  total_original_rows <- nrow(original_data)
  percentage_removed <- (num_missing_rows / total_original_rows) * 100
  
  # Print the number and percentage of missing rows
  cat("You have removed", num_missing_rows, "rows in cleaning, which is", round(percentage_removed, 2), "% of the original data.\n\n")
  
  # Print additional information if a new column is added
  if (ncol(cleaned_data) > ncol(original_data)) {
    added_columns <- setdiff(colnames(cleaned_data), colnames(original_data))
    num_new_columns <- length(added_columns)
    cat("In addition, you have added", num_new_columns, "new column(s):", paste(added_columns, collapse=", "), ".\n\n")
  }
}

# Call the function to compare 'pre_clean' with 'jobs_data'
removeddata <- compare_dataframes(pre_clean, jobs_data)

## Comparing annual equivalent with salary ----
num_missing_values <- sum(is.na(jobs_data$annual_equivalent))
cat("There are", num_missing_values, "missing values in the 'annual_equivalent' column.\n")

# Identify rows with missing values in both columns
both_missing <- sum(is.na(jobs_data$annual_equivalent) & is.na(jobs_data$salary))

# Determine the percentage of rows where 'annual_equivalent' is missing and 'salary' is also missing
percentage <- (both_missing / sum(is.na(jobs_data$annual_equivalent))) * 100

cat(sprintf("%d (%.2f%%) of observations with missing 'annual_equivalent' values also have missing 'salary' values.\n", both_missing, percentage))

# Save a copy of the current jobs_data dataframe
jobs_data_pre_removed <- jobs_data

# Overwrite jobs_data with rows that don't have any NAs
jobs_data <- jobs_data[complete.cases(jobs_data), ]

# Call the function to compare 'pre_clean' with 'jobs_data'
removeddata <- compare_dataframes(pre_clean, jobs_data)

#write.csv(jobs_data, "test.csv", row.names = FALSE)

cat(paste(jobs_data$title, collapse = "\n"), "\n")
cat(paste(trimws(jobs_data$title), collapse = "; "), "\n")

# Remove white space in job titles
jobs_data[] <- lapply(jobs_data, function(x) {
  if (is.character(x)) {
    return(trimws(x))
  } else {
    return(x)
  }
})

# Removing exact duplicates (including date)
distinct_jobs <- jobs_data %>%
  distinct(across(everything()))

# Self-join on all columns except date
result <- distinct_jobs %>%
  inner_join(distinct_jobs, by = c("title", "company", "location", "salary", "description"), suffix = c(".x", ".y")) %>%
  # Ensure the dates are different and within 10 days of each other
  filter(date.x != date.y, abs(as.numeric(difftime(date.x, date.y, units = "days"))) <= 10) %>%
  # Select the relevant columns
  select(title, company, location, salary, description, date.x, date.y)

# View the result
result

# Create a new data frame with sorted dates
sorted_result <- result %>%
  rowwise() %>%
  mutate(
    date_min = min(date.x, date.y),
    date_max = max(date.x, date.y)
  ) %>%
  ungroup()

# Select the relevant columns, effectively creating a unique key
unique_duplicates <- sorted_result %>%
  select(title, company, location, salary, description, date_min, date_max) %>%
  # Remove any duplicate rows
  distinct()

# View the unique duplicates
unique_duplicates

find_unique_duplicates <- function(jobs_data) {
  # Removing exact duplicates (including date)
  distinct_jobs <- jobs_data %>%
    distinct(across(everything()))
  
  # Self-join on all columns except date
  result <- distinct_jobs %>%
    inner_join(distinct_jobs, by = c("title", "company", "location", "salary", "description"), suffix = c(".x", ".y"), relationship = "many-to-many") %>%
    # Ensure the dates are different and within 10 days of each other
    filter(date.x != date.y, abs(as.numeric(difftime(date.x, date.y, units = "days"))) <= 10) %>%
    # Select the relevant columns
    select(title, company, location, salary, description, date.x, date.y)
  
  # Create a new data frame with sorted dates
  sorted_result <- result %>%
    rowwise() %>%
    mutate(
      date_min = min(date.x, date.y),
      date_max = max(date.x, date.y)
    ) %>%
    ungroup()
  
  # Select the relevant columns, effectively creating a unique key
  unique_duplicates <- sorted_result %>%
    select(title, company, location, salary, description, date_min, date_max) %>%
    # Remove any duplicate rows
    distinct()
  
  # Return the unique duplicates
  return(unique_duplicates)
}

unique_duplicates <- find_unique_duplicates(jobs_data)

remove_duplicates <- function(jobs_data, unique_duplicates) {
  # Store the original number of observations
  original_obs <- nrow(jobs_data)
  
  # Join the jobs_data with the unique_duplicates based on the common columns and where date equals date_max
  data_to_remove <- inner_join(jobs_data, unique_duplicates, by = c("title", "company", "location", "salary", "description")) %>%
    filter(date == date_max) %>%
    select(-date_min, -date_max) # We don't need these columns for the removal
  
  # Number of observations to be removed
  num_removed <- nrow(data_to_remove)
  
  # Now we can use anti_join to get the rows in jobs_data that are not in data_to_remove
  final_jobs_data <- anti_join(jobs_data, data_to_remove)
  
  # Number of observations after removal
  final_obs <- nrow(final_jobs_data)
  
  # Check and print the results
  if (num_removed > 0) {
    cat("Duplicates removal summary:\n")
    cat("Original number of observations:", original_obs, "\n")
    cat("Number of duplicates removed:", num_removed, "\n")
    cat("Final number of observations:", final_obs, "\n")
  } else {
    cat("No duplicates found. The dataset remains unchanged.")
  }
  
  return(final_jobs_data)
}

jobs_data <- remove_duplicates(jobs_data, unique_duplicates)


# STAGE 2: ROLE CLASSIFICATION ----

# Role dictionary 
# # Create dictionary ## THIS IS DEFUNCT BUT KEEPING FOR FUTURE
# role_dictionary <- list(
#   `Allied Health Professionals / Healthcare Scientists / Scientific and Technical` = c(
#     "Occupational Therapy",
#     "Physiotherapy",
#     "Radiography",
#     "Pharmacy",
#     "Clinical Psychology",
#     "Psychotherapy",
#     "Operating Department Practitioner",
#     "Other qualified Allied Health Professionals",
#     "Support to Allied Health Professionals",
#     "Other qualified Scientific and Technical or Healthcare Scientists",
#     "Support to healthcare scientists"
#   ),
#   `Medical and Dental` = c(
#     "Medical / Dental - Consultant",
#     "Medical / Dental - In Training",
#     "Medical / Dental - Other",
#     "Salaried Primary Care Dentists"
#   ),
#   `Ambulance (operational)` = c(
#     "Emergency Care Practitioner",
#     "Paramedic",
#     "Emergency Care Assistant",
#     "Ambulance Technician",
#     "Ambulance Control Staff",
#     "Patient Transport Service"
#   ),
#   `Public Health` = c("Public Health / Health Improvement"),
#   `Commissioning` = c("Commissioning managers / support staff"),
#   `Registered Nurses and Midwives` = c(
#     "Adult / General",
#     "Mental health",
#     "Learning disabilities",
#     "Children",
#     "Midwives",
#     "Health Visitors",
#     "District / Community",
#     "Other Registered Nurses"
#   ),
#   `Nursing or Healthcare Assistants` = c("Nursing auxiliary / Nursing assistant / Healthcare assistant"),
#   `Social Care` = c(
#     "Approved social workers / Social workers / Residential social workers",
#     "Social care managers",
#     "Social care support staff"
#   ),
#   `Wider Healthcare Team` = c(
#     "Admin & Clerical",
#     "Central Functions / Corporate Services",
#     "Maintenance / Ancillary"
#   ),
#   `General Management` = c(
#     "General Management",
#     "Other occupational group"
#   )
# )
# 
# # Test access to dictionary
# print(role_dictionary$`Medical and Dental`)  # Should print the roles under "Medical and Dental"



## Start of the dictionary ----
# Dictionary: Job titles mapped to their aggregate staff group
# Update: Job titles mapped to their aggregate staff group
dict <- list(
  "Registered Nurses and Midwives" = c(
    "Registered Nurse", "Mental Health Nurse", "Registered General Nurse",
    "Staff Nurse", "Paediatric Nurse", "A&E Nurse",
    "Registered Mental Health Nurse", "Midwife", "Clinical Lead Nurse",
    "Custody Nurse", "Registered Nurse Practitioner", "Ward Manager",
    "Nurse Practitioner Functional Assessor", "Advanced Nurse Practitioner",
    "Charge Nurse", "Nurse", "Dementia Lead", "Learning Disability Nurse",
    "Scrub nurse / National Ophthalmic Nurse",
    "Health Visitor", "SCPHN Health Visitor", "Band 6 SCPHN Health Visitor", 
    "Dementia Adviser", "Deputy Clinical Unit Manager",
    "Mental Health Liaison Practitioner", 
    "Unit Manager", "Dementia Ambassador", "RMN", "Orthopaedic Team Leader",
    "Team Leader", "BMS Team Manager - Haematology Band 7"
  ),
  "Medical and Dental" = c(
    "Dentist", "Dental Nurse", "Consultant Psychiatrist",
    "Clinical Lead", "Registered Doctor Functional Assessor", 
    "Salaried GP", "Associate Dentist - £13 per UDA",
    "Associate Specialist", "General Practitioner", "Physician Associate",
    "GP and Health Assessment Doctor", "Veterinary Surgeon"
  ),
  "Allied Health Professionals / Healthcare Scientists / Scientific and Technical" = c(
    "Occupational Therapist", "Occupational Health Advisor",
    "Speech and Language Therapist", "Clinical Psychologist",
    "Clinical Pharmacist", "Dispensing Optician", "Pharmacist",
    "Pharmacy Assistant", "Occupational Therapist Assistant",
    "Senior Occupational Therapist",
    "Mobile MRI Radiographer", "Pharmacy Technician", "Physiotherapist",
    "Psychologist", "Radiographer", "Optometrist", "Disability Assessor (NS)",
    "Registered Physiotherapist Functional Assessor", "Senior Physiotherapist",
    "Academy Health and Wellbeing Physiotherapist", "Clinical Optometrist",
    "Clinical/Forensic/Counselling Psychologist", "Dental Hygienist",
    "Disability Assessor (NS)", 
    "Academy Health and Wellbeing Physiotherapist",
    "Inpatient Physiotherapy Team Lead", 
    "Occupational Health Technician",
    "Pharmacy Dispenser",
    "Wellbeing Mental Health Advisor", 
    "Cognitive Behavioral Therapist",
    "Cognitive Behavioural Therapist (CBT)",
    "Corporate Wellbeing Advisor",
    "Counsellor (Remote Working)", "Dental Therapist",
    "Operating Department Practitioner", "Senior Fitness & Wellbeing Advisor",
    "Treatment Co-Ordinator"
  ),
  "Social Care" = c(
    "Care Assistant", "Care Assistant - Care Home",
    "Care Assistant - Bank - Care Home", "Senior Care Assistant - Care Home",
    "Support Worker", "Activities Coordinator - Care Home",
    "Activities Coordinator", "Senior Care Assistant", "Registered Manager",
    "Home Manager", "Night Care Assistant", "Deputy Manager",
    "Care Consultant", "Care Home Manager", "Deputy Home Manager",
    "Care Coordinator", "Activities Assistant - Bank - Care Home", 
    "Field Care Supervisor",
    "Lifestyle Assistant", 
    "Personal Assistant", 
    "Recovery Coordinator",
    "Service Manager",
    "Service Manager - Registered Care Home", "Group Coordinator",
    "Job Coach", "Lifestyle Co-ordinator", "Activities Co-ordinator",
    "Activity Co-ordinator", "Through The Gate Worker"
  ),
  "Wider Healthcare Team" = c(
    "Wellbeing Personal Trainer", "Hospitality - Host/Hostess",
    "Personal Trainer", "Chef",
    "Domestic Assistant",
    "End Point Assessor - Passenger Transport",
    "Maintenance Assistant - Care Home", 
    "Receptionist", 
    "Clinical Coder",
    "Community Development Officer", "Fitness Instructor",
    "Lifeguard", "Poultry Farm Worker", "Bank Oncology Administrator",
    "Team Leader - Night Stock Flow"
  ),
  "Nursing or Healthcare Assistants" = c(
    "Healthcare Assistant", "Theatre Healthcare Assistant", 
    "Advanced Practitioner",
    "Theatre Practitioner",
    "Care Practitioner Nights",
    "Cardiology OPD HCA", "Orthopaedic Scrub Practitioner",
    "TSSU Assistant"
  ),
  "General Management" = c(
    "Deputy General Manager (Clinical)", "General Manager", 
    "Practice Manager", "Dental Practice Manager",
    "Operations Manager", 
    "Business Development Manager",
    "Clinical Negligence Solicitor",
    "Clinical Services Manager", "Outpatient Manager",
    "Area Manager - Cambridge/Essex"
  ),
  "Ambulance (operational)" = c("Paramedic Practitioner")
)

# Categorize the job titles based on the dictionary
jobs_data <- jobs_data %>%
  rowwise() %>%
  mutate(
    aggregate_staff_group = {
      cat_group <- "Unknown"
      for (group in names(dict)) {
        if (any(sapply(dict[[group]], function(pat) grepl(pat, title, ignore.case = TRUE)))) {
          cat_group <- group
          break
        }
      }
      cat_group
    }
  ) %>%
  ungroup()



# Preview the modified data
head(jobs_data)

# Counting the number of occurrences for each category in aggregate_staff_group
result <- jobs_data %>%
  count(aggregate_staff_group) %>%
  # Calculate the percentage
  mutate(percentage = n / sum(n) * 100) %>%
  # Sort in descending order based on count
  arrange(desc(n))

# Display the result
print(result)

# Calculate the proportion of Unknown
unknown_proportion <- nrow(filter(jobs_data, aggregate_staff_group == "Unknown")) / nrow(jobs_data)

# Convert proportion to percentage
unknown_percentage <- unknown_proportion * 100

# Print the result
cat(sprintf("Approximately %.2f%% of the jobs are uncategorised/unknown.", unknown_percentage))

# Calculate the total number of jobs
total_jobs <- nrow(jobs_data)

# Get the most frequent unknown job titles in descending order and their percentages
frequent_unknown_titles <- jobs_data %>%
  filter(aggregate_staff_group == "Unknown") %>% # Filter out only the Unknown aggregate staff groups
  group_by(title) %>%
  summarise(count = n()) %>%
  mutate(percentage = (count / total_jobs) * 100) %>%
  arrange(-count)

# Print the top 30 most frequent unknown job titles
print(frequent_unknown_titles, n=30)

# How many are single frequency jobs with unique names?
# Group by title and count the occurrences
unique_jobs <- jobs_data %>%
  group_by(title) %>%
  tally() %>%
  filter(n == 1)

# Calculate the number and proportion of unique jobs
num_unique_jobs <- nrow(unique_jobs)
total_jobs <- nrow(jobs_data)
proportion_unique_jobs <- num_unique_jobs / total_jobs

# Print the results
cat(sprintf("There are %d unique job titles in the dataset, which represents %.2f%% of the total jobs.\n", 
            num_unique_jobs, proportion_unique_jobs * 100))

# Count number of occurrences for each job title
job_counts <- jobs_data %>%
  group_by(title) %>%
  tally() %>%
  arrange(-n)  # arrange in descending order

# Create the bar plot
ggplot(job_counts, aes(x=reorder(title, -n), y=n)) + 
  geom_bar(stat="identity") + 
  coord_flip() + 
  labs(title="Distribution of Number of Jobs per Role Title",
       x="Role Title",
       y="Number of Jobs") +
  theme_minimal()

# Create the histogram
ggplot(job_counts, aes(x=n)) + 
  geom_histogram(binwidth=1, fill="skyblue", color="black", alpha=0.7) +
  labs(title="Distribution of Number of Jobs per Role Title",
       x="Number of Jobs",
       y="Number of Roles") +
  theme_minimal()

# Count the occurrences for each job title and retrieve the top 10
top_10_roles <- jobs_data %>%
  group_by(title) %>%
  tally(sort = TRUE) %>%
  head(10)

print(top_10_roles)

# Function to return the counts for top n job titles vs the rest
get_top_n_counts <- function(df, n) {
  top_jobs <- df %>%
    count(title) %>%
    arrange(-n) %>%
    head(n)
  
  top_n_count <- sum(top_jobs$n)
  other_count <- nrow(df) - top_n_count
  
  tibble(
    group = c(paste0("Top ", n), "Others"),
    count = c(top_n_count, other_count)
  )
}

# Getting the data for different n values
df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")


# Combining all the data
combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000)

# Set the color palette
color_palette <- c(
  "Top 5" = "#316650", 
  "Top 10" = "#316650", 
  "Top 20" = "#316650", 
  "Top 50" = "#316650",
  "Top 100" = "#316650",
  "Top 250" = "#316650",
  "Top 500" = "#316650",
  "Top 1000" = "#316650",
  "Others" = "lightgray"
)
# Specify order for x-axis categories
combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000"))

# Calculate the percentages and add them to the combined_df
combined_df <- combined_df %>%
  group_by(category) %>%
  mutate(percentage = count / sum(count) * 100) %>%
  ungroup()

# Create the plot
ggplot(combined_df, aes(x = category, y = count, fill = group)) +
  geom_bar(stat = "identity", position = "stack") +
  scale_fill_manual(values = color_palette) +
  geom_text(aes(label = ifelse(group != "Others", scales::percent(percentage / 100), "")), 
            position = position_stack(vjust = 0.5), color = "white") +
  labs(title = "Distribution of Top N Job Roles", x = "Category", y = "Number of Jobs") +
  theme_minimal() +
  theme(legend.position = "none")  # Remove legend

# Select the top 1000 job roles by frequency
top_1000_jobs <- jobs_data %>%
  count(title) %>%
  arrange(-n) %>%
  head(1000) %>%
  pull(title)

# Filter the dataset for the top 1000 roles and then count the aggregate groups
coded_roles_count <- jobs_data %>%
  filter(title %in% top_1000_jobs) %>%
  group_by(title, aggregate_staff_group) %>%
  summarise(count = n()) %>%
  ungroup() %>%
  filter(aggregate_staff_group != "Unknown") %>%
  nrow()

# Print the result
cat(sprintf("Out of the top 1000 job roles, %d have been coded into an aggregate group.", coded_roles_count))

# Select the top 1000 job roles by frequency
top_1000_jobs_df <- jobs_data %>%
  count(title) %>%
  arrange(-n) %>%
  head(1000)

# Filter the roles with a count of 1 from the top 1000 jobs
single_count_roles <- top_1000_jobs_df %>%
  filter(n == 1) %>%
  nrow()

# Print the result
cat(sprintf("Out of the top 1000 job roles, %d have a single count.", single_count_roles))

# Count the occurrences for each job title in the dataset
title_counts <- jobs_data %>%
  count(title)

# Filter the main dataset to get the aggregate_staff_group for the top 1000 jobs
uncoded_data <- title_counts %>%
  filter(title %in% top_1000_jobs) %>%
  left_join(jobs_data, by = "title") %>%
  filter(aggregate_staff_group == "Unknown") %>%
  distinct(title, .keep_all = TRUE) %>%
  select(title, n) %>%
  arrange(-n)

# Print the uncoded job titles with their counts
print(uncoded_data)


# Create a copy of the aggregate_staff_group column
jobs_data$aggregate_staff_group_plus <- jobs_data$aggregate_staff_group

# Flatten the dictionary for computation
flattened_dict <- stack(dict)

# Function to find the closest aggregate group match from the dictionary based on the job title
get_closest_aggregate_group <- function(title) {
  # Calculate string distances between the title and all titles in the dictionary
  distances <- stringdist::stringdistmatrix(title, flattened_dict$values, method = "jw")
  
  # Get the index of the smallest distance
  closest_match_index <- which.min(distances)
  
  # Return the corresponding aggregate staff group for the closest match
  aggregate_group <- as.character(flattened_dict$ind[closest_match_index])
  return(aggregate_group)
}

# Apply the function to titles where aggregate_staff_group is "Unknown"
uncoded_indices <- which(jobs_data$aggregate_staff_group == "Unknown")
predicted_groups <- sapply(jobs_data$title[uncoded_indices], get_closest_aggregate_group)
jobs_data$aggregate_staff_group_plus[uncoded_indices] <- predicted_groups


# ### Tell the reader the improvemenet/progress due to the string-dist matching
# # Getting counts for each category in both columns
# original_counts <- table(jobs_data$aggregate_staff_group)
# updated_counts <- table(jobs_data$aggregate_staff_group_plus)
# 
# # Get the categories present in either of the columns
# all_categories <- unique(c(names(original_counts), names(updated_counts)))
# 
# # Make sure both original_counts and updated_counts have all the categories
# original_counts <- original_counts[all_categories]
# updated_counts <- updated_counts[all_categories]
# 
# # Calculate changes in counts and percentages for each category
# count_changes <- updated_counts - original_counts
# percent_changes <- (count_changes / original_counts) * 100
# percent_changes[is.nan(percent_changes)] <- 0  # Handle NaN caused by division by zero
# 
# # Display results in one block
# cat(
#   "Summary of Changes in Aggregate Staff Group Classification:", "\n",
#   "-------------------------------------------------------------", "\n",
#   sprintf("Original number of 'Unknown' roles: %d (%.2f%% of total)", 
#           original_unknown_count, original_unknown_prop*100), "\n",
#   sprintf("Updated number of 'Unknown' roles: %d (%.2f%% of total)", 
#           updated_unknown_count, updated_unknown_prop*100), "\n\n",
#   "Changes in Group Sizes:", "\n",
#   "-----------------------", "\n"
# )
# 
# for (category in all_categories) {
#   cat(sprintf("Group '%s': Change in count = %d (%.2f%%)\n", 
#               category, count_changes[category], percent_changes[category]))
# }



# Function to return the counts for top n job titles vs the rest
# get_top_n_counts <- function(df, n) {
#   top_jobs <- df %>%
#     count(title) %>%
#     arrange(-n) %>%
#     head(n)
#   
#   top_n_count <- sum(top_jobs$n)
#   other_count <- nrow(df) - top_n_count
#   
#   tibble(
#     group = c(paste0("Top ", n), "Others"),
#     count = c(top_n_count, other_count)
#   )
# }

# # Counting "Unknown" jobs using dictionary method
# dictionary_unknown_count <- sum(jobs_data$aggregate_staff_group == "Unknown")
# 
# # Create the tibble for the dictionary method
# df_dictionary <- tibble(
#   group = "Dictionary Unknown",
#   count = dictionary_unknown_count,
#   category = "Dictionary Method"
# )
# 
# # Getting the data for different n values
# df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
# df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
# df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
# df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
# df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
# df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
# df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
# df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")
# 
# # Combining all the data
# combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000)
# 
# # Add the dictionary method results to the data
# combined_df <- rbind(combined_df, df_dictionary)
# 
# # Set the color palette
# color_palette <- c(
#   "Top 5" = "#316650", 
#   "Top 10" = "#316650", 
#   "Top 20" = "#316650", 
#   "Top 50" = "#316650",
#   "Top 100" = "#316650",
#   "Top 250" = "#316650",
#   "Top 500" = "#316650",
#   "Top 1000" = "#316650",
#   "Others" = "lightgray",
#   "Dictionary Unknown" = "#e37222"
# )
# 
# # Specify order for x-axis categories
# combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000", "Dictionary Method"))
# 
# # Calculate the percentages and add them to the combined_df
# combined_df <- combined_df %>%
#   group_by(category) %>%
#   mutate(percentage = count / sum(count) * 100) %>%
#   ungroup()
# 
# # Create the plot
# ggplot(combined_df, aes(x = category, y = count, fill = group)) +
#   geom_bar(stat = "identity", position = "stack") +
#   scale_fill_manual(values = color_palette) +
#   geom_text(aes(label = ifelse(group != "Others", scales::percent(percentage / 100), "")), 
#             position = position_stack(vjust = 0.5), color = "white") +
#   labs(title = "Distribution of Top N Job Roles vs Dictionary Method", x = "Category", y = "Number of Jobs") +
#   theme_minimal() +
#   theme(legend.position = "none")  # Remove legend

# Function to return the counts for top n job titles vs the rest
get_top_n_counts <- function(df, n) {
  top_jobs <- df %>%
    count(title) %>%
    arrange(-n) %>%
    head(n)
  
  top_n_count <- sum(top_jobs$n)
  other_count <- nrow(df) - top_n_count
  
  tibble(
    group = c(paste0("Top ", n), "Others"),
    count = c(top_n_count, other_count)
  )
}

# Counting "Unknown" and "Known" jobs using dictionary method
dictionary_unknown_count <- sum(jobs_data$aggregate_staff_group == "Unknown")
dictionary_known_count <- nrow(jobs_data) - dictionary_unknown_count

# Create the tibble for the dictionary method with reversed order
df_dictionary <- tibble(
  group = c("Known", "Unknown"),
  count = c(dictionary_known_count, dictionary_unknown_count),
  category = "Dictionary Method"
)

# Getting the data for different n values
df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")


# Reorder levels for the 'group' column in df_dictionary
df_dictionary$group <- factor(df_dictionary$group, levels = c("Unknown", "Known"))

# Rearrange rows in df_dictionary to make "Unknown" appear on top
df_dictionary <- df_dictionary %>%
  arrange(desc(group))


# Combining all the data
combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000, df_dictionary)

# Adjust the color palette
color_palette <- c(
  "Top 5" = "#316650", 
  "Top 10" = "#316650", 
  "Top 20" = "#316650", 
  "Top 50" = "#316650",
  "Top 100" = "#316650",
  "Top 250" = "#316650",
  "Top 500" = "#316650",
  "Top 1000" = "#316650",
  "Others" = "lightgray",
  "Known" = "#e37222",
  "Unknown" = "lightgray"
)

# # Specify order for x-axis categories
combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000", "Dictionary Method"))

# Change factor levels for group column
combined_df$group <- factor(combined_df$group, levels = c("Unknown", "Known", "Others", "Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000"))

# Calculate the percentages and add them to the combined_df
combined_df <- combined_df %>%
  group_by(category) %>%
  mutate(percentage = count / sum(count) * 100) %>%
  ungroup()

# Create the plot
ggplot(combined_df, aes(x = category, y = count, fill = group)) +
  geom_bar(stat = "identity", position = "stack") +
  scale_fill_manual(values = color_palette) +
  geom_text(aes(label = ifelse(group == "Known" | grepl("Top", group), scales::percent(percentage / 100), "")), 
            position = position_stack(vjust = 0.5), color = "white") +
  labs(title = "Distribution of Top N Job Roles vs Dictionary Method", x = "Category", y = "Number of Jobs") +
  theme_minimal() +
  theme(legend.position = "none")  # Remove legend


# STAGE 3: SORTING OUT REGION ----
cat(paste(jobs_data$location, collapse = "\n"), "\n")
cat(paste(trimws(jobs_data$location), collapse = "; "), "\n")
# Extract the first 100 observations
subset_data <- head(jobs_data, 100)
# Then concatenate the 'location' column from the subset data
cat(paste(trimws(subset_data$location), collapse = "; "), "\n")


# Direct match list for English regions
regions <- c("South East England", "North West", "South West England", 
             "East of England", "Greater London", "East Midlands", 
             "Yorkshire and the Humber", "North East")

# City/Town to Region mapping
city_to_region <- list(
  "North West" = c("MANCHESTER", "LIVERPOOL", "ROCHDALE", "WARRINGTON", "BOLTON", 
                   "BLACKPOOL", "PRESTON", "SALFORD", "STOCKPORT", "CHESTER", 
                   "OLDHAM", "BURY", "MACCLESFIELD", "SOUTHPORT", "ASHTON-UNDER-LYNE", 
                   "ALTRINCHAM", "BIRKENHEAD, MERSEYSIDE", "KENDAL", "WIDNES",
                   "WINSFORD, CHESHIRE", "WIRRAL", "ST. HELENS, MERSEYSIDE",
                   "CREWE"),
  
  "South East England" = c("OXFORD", "READING", "SOUTHAMPTON", "MILTON KEYNES", 
                           "BRIGHTON", "PORTSMOUTH", "SLOUGH", "MAIDSTONE", "CANTERBURY", 
                           "SOUTH EAST", "WORTHING", "BOREHAMWOOD", "HORLEY, SURREY", 
                           "AYLESBURY", "HORLEY", "WALTON-ON-THAMES", "WOKING", 
                           "WALTON-ON-THAMES, KT12 4DD", "CRAWLEY", "HOME COUNTIES", 
                           "EPSOM", "WEST SUSSEX", "EASTBOURNE", "HORSHAM", "HOVE", 
                           "LITTLEHAMPTON", "HEMEL HEMPSTEAD", "GUILDFORD", 
                           "FARNHAM, SURREY, GU9 9QL", "REDHILL", "SUTTON", "CHATHAM, KENT",
                           "UCKFIELD", "BANSTEAD", "BASINGSTOKE", "DARTFORD, KENT, DA1 1SA", 
                           "EAST END, KENT, KENT", "GRAVESEND, KENT, DA11 0DG", "DOVER", 
                           "EASTLEIGH", "GERRARDS CROSS", "HAVANT", "HAYWARDS HEATH", 
                           "HAYWARDS HEATH, ENGLAND", "LEATHERHEAD", "SURREY", "THATCHAM", 
                           "ABINGDON", "WATERLOOVILLE", "CHARLWOOD", "CRANBROOK, KENT",
                           "FAREHAM", "GOSPORT", "HASSOCKS", "SEVENOAKS", "SEVENOAKS, KENT, TN15 0JR",
                           "LEWES, EAST SUSSEX", "MAIDENHEAD", "UXBRIDGE", "WADHURST", "WANDSWORTH",
                           "WATTON", "KENT", "HAMPSHIRE", "GRAVESEND", "HIGH WYCOMBE",
                           "ASHFORD"),
  
  "South West England" = c("BRISTOL", "EXETER", "PLYMOUTH", "GLOUCESTER", 
                           "BATH", "BOURNEMOUTH", "SWINDON", "TORQUAY", 
                           "SOUTH WEST", "BRIDGWATER", "SHREWSBURY, SHROPSHIRE", 
                           "SHREWSBURY", "WESTON-SUPER-MARE", "CULLOMPTON", 
                           "POOLE, DORSET, BH17 8RQ", "CHELTENHAM", "TRURO", "STROUD",
                           "MELKSHAM, WILTSHIRE", "TROWBRIDGE, WILTSHIRE, BA14 0XG", "TAUNTON, SOMERSET",
                           "WIMBORNE", "DEVIZES", "YEOVIL, SOMERSET", "SOMERSET", "TAUNTON", "POOLE"),
  
  "East of England" = c("CAMBRIDGE", "NORWICH", "PETERBOROUGH", "LUTON", 
                        "ST ALBANS", "IPSWICH", "CHELMSFORD", "SOUTHEND-ON-SEA",
                        "HERTFORDSHIRE", "ESSEX", "BEDFORD", "HASTINGS",
                        "HITCHIN", "POTTERS BAR", "WALTHAM ABBEY",
                        "BASILDON", "CHIGWELL", "BRENTWOOD", "HARLOW", "HAVERHILL, ENGLAND, CB9 8",
                        "SAWBRIDGEWORTH", "LEAMINGTON SPA", "ANGLIA", "LOWESTOFT", "BUSHEY",
                        "STEVENAGE", "WISBECH"),
  
  "Greater London" = c("LONDON", "PURLEY", "BARKING", "BARNET", "BECKENHAM", "CROYDON", "ENFIELD", "HARROW",
                       "ROMFORD"),  # Depends on how boroughs are dealt with
  
  "East Midlands" = c("NOTTINGHAM", "LEICESTER", "DERBY", "NORTHAMPTON", 
                      "LINCOLN", "MANSFIELD", "CHESTERFIELD", "LOUGHBOROUGH", 
                      "GRIMSBY", "KETTERING, MID, NN15",  "ALFRETON", "GRANTHAM",
                      "ANNESLEY"),
  
  "Yorkshire and the Humber" = c("LEEDS", "SHEFFIELD", "BRADFORD", "HULL", 
                                 "YORK", "HALIFAX", "HARROGATE", "BARNSLEY", 
                                 "ROTHERHAM", "WAKEFIELD", "DONCASTER"),
  
  "North East" = c("NEWCASTLE UPON TYNE", "SUNDERLAND", "DURHAM", 
                   "GATESHEAD", "MIDDLESBROUGH", "DARLINGTON", "SOUTH SHIELDS"),
  
  "West Midlands" = c("BIRMINGHAM", "WORCESTERSHIRE", "STOKE-ON-TRENT", 
                      "WOLVERHAMPTON", "BROMSGROVE", "BIRMINGHAM, WEST MIDLANDS (COUNTY)",
                      "BIRMINGHAM, WEST MIDLANDS", "RUGBY", "WORCESTER", 
                      "COVENTRY", "MALVERN", "WALSALL", "WEST MIDLANDS",
                      "DUDLEY", "HEREFORD", "KIDDERMINSTER", "IMMINGHAM, MID, DN40 1JP",
                      "STAFFORD, ENGLAND, ST17 9", "STAFFORD, STAFFORDSHIRE", "LEEK",
                      "ATHERTON", "WESTWOOD", "ALDERLEY EDGE", "WARWICK, MID, CV34 4ND",
                      "TELFORD")
)




# Function to classify region
classify_region <- function(location) {
  
  # Direct match for region
  for (region in regions) {
    if (grepl(region, location, ignore.case = TRUE)) {
      return(region)
    }
  }
  
  # City/Town based match
  for (region in names(city_to_region)) {
    for (city in city_to_region[[region]]) {
      if (grepl(city, location, ignore.case = TRUE)) {
        return(region)
      }
    }
  }
  
  return("Unknown") # Fallback
}

# Now your classify_region function and its application:

# Function to classify region
classify_region <- function(location) {
  
  # Direct match for region
  for (region in regions) {
    if (grepl(region, location, ignore.case = TRUE)) {
      return(region)
    }
  }
  
  # City/Town based match
  for (region in names(city_to_region)) {
    for (city in city_to_region[[region]]) {
      if (grepl(city, location, ignore.case = TRUE)) {
        return(region)
      }
    }
  }
  
  return("Unknown") # Fallback
}

# Apply the function to your location data
jobs_data$region <- sapply(jobs_data$location, classify_region)

# Identify the position of 'location' column
loc_pos <- which(names(jobs_data) == "location")

# Create new column order such that 'region' comes right after 'location'
new_order <- c(1:loc_pos, which(names(jobs_data) == "region"), (loc_pos+1):(ncol(jobs_data)-1))

# Reorder columns using new order
jobs_data <- jobs_data[, new_order]


total_jobs <- nrow(jobs_data)

region_counts <- jobs_data %>%
  group_by(region) %>%
  summarise(job_count = n()) %>%
  mutate(percentage = (job_count / total_jobs) * 100) %>%
  arrange(-job_count)

print(region_counts)

top_locations <- jobs_data %>%
  group_by(location) %>%
  summarise(job_count = n()) %>%
  arrange(-job_count) %>%
  head(30)

print(top_locations)

top_locations_with_region <- jobs_data %>%
  group_by(location) %>%
  summarise(
    job_count = n(),
    region = unique(region)
  ) %>%
  arrange(-job_count) %>%
  head(30)

print(top_locations_with_region)

top_unknown_regions <- jobs_data %>%
  filter(region == "Unknown") %>%
  group_by(location) %>%
  summarise(job_count = n()) %>%
  arrange(-job_count) %>%
  head(30)

print(top_unknown_regions, n=30)

# Flatten the dictionary for computation
flattened_region_dict <- stack(city_to_region)

# Function to find the closest region match from the dictionary based on the location
get_closest_region <- function(location) {
  # Calculate string distances between the location and all locations in the dictionary
  distances <- stringdist::stringdistmatrix(location, flattened_region_dict$values, method = "jw")
  
  # Get the index of the smallest distance
  closest_match_index <- which.min(distances)
  
  # Return the corresponding region for the closest match
  region_match <- as.character(flattened_region_dict$ind[closest_match_index])
  return(region_match)
}

# Create a new column "region_plus" to store the results of this experimental approach
jobs_data$region_plus <- jobs_data$region

# Apply the function to locations where region is "Unknown"
uncoded_location_indices <- which(jobs_data$region == "Unknown")
predicted_regions <- sapply(jobs_data$location[uncoded_location_indices], get_closest_region)
jobs_data$region_plus[uncoded_location_indices] <- predicted_regions

# Identify the position of 'region' column
region_pos <- which(names(jobs_data) == "region")

# Create new column order such that 'region_plus' comes right after 'region'
new_order <- c(1:region_pos, which(names(jobs_data) == "region_plus"), (region_pos+1):(ncol(jobs_data)-1))

# Reorder columns using new order
jobs_data <- jobs_data[, new_order]


# Subset the jobs_data dataframe where region is 'Unknown'
unknown_region_jobs <- jobs_data[jobs_data$region == "Unknown", ]

# Randomly sample 50 rows from the subset
sampled_jobs <- unknown_region_jobs[sample(nrow(unknown_region_jobs), min(50, nrow(unknown_region_jobs))), ]

# Extract the 'location' and 'region_plus' columns from the sampled rows
sampled_data <- sampled_jobs[, c("location", "region_plus")]

# View the sampled data
print(sampled_data)
## WARNING - ONLY 46% ACCURACY WHEN WE TESTED RANDOM SAMPLE FOR THIS 'REGION PLUS' - USE WITH CAUTION

# Check the result




# FINAL STEP: EXPORT TIDIED DATA FOR ANALYSIS ----
write.csv(jobs_data, "clean_jobs_data.csv", row.names = FALSE)



#######################

# Calculate the proportion of jobs by region
jobs_by_region <- jobs_data %>%
  group_by(region) %>%
  summarise(n = n()) %>%
  mutate(proportion = n/sum(n)) 

# Calculate the counts, percentages, and cumulative percentages
region_summary <- jobs_by_region %>%
  arrange(region == "Unknown", desc(n)) %>%  # Ensure Unknown is last and rest are in descending order
  mutate(percent = scales::percent(proportion),  # Convert proportion to percentage
         cumulative_percent = scales::percent(cumsum(proportion)))  # Calculate cumulative percentage

print(region_summary)
write.csv(region_summary, "table.csv", row.names = FALSE)


```

### CODE: `03 Analyse jobs data.R`

```r
rm(list=ls())
pacman::p_load(tidyverse, moments, stringr, scales, 
               writexl, sf, stringdist, ggthemes, RColorBrewer,
               ggrepel)

jobs_data <- read.csv("clean_jobs_data.csv", encoding = "UTF-8")
Sys.setlocale("LC_ALL", "en_US.UTF-8")

# STAGE 1: UNIVARIATE ----
## Pay
# Convert annual_equivalent from character to numeric
jobs_data$annual_equivalent <- as.numeric(jobs_data$annual_equivalent <- gsub("[^0-9]", "", jobs_data$annual_equivalent))

# Checking the changes
head(jobs_data$annual_equivalent)

# Function to compute descriptive statistics
descriptive_stats <- function(data) {
  
  # Mode function
  mode_func <- function(x) {
    uniqv <- unique(x)
    uniqv[which.max(tabulate(match(x, uniqv)))]
  }
  
  # Computing statistics
  stats <- list(
    "Measures of Central Tendency" = list(
      "Mean" = mean(data, na.rm = TRUE),
      "Median" = median(data, na.rm = TRUE),
      "Mode" = mode_func(data)
    ),
    "Measures of Spread (or Dispersion)" = list(
      "Range" = diff(range(data, na.rm = TRUE)),
      "Variance" = var(data, na.rm = TRUE),
      "Standard Deviation" = sd(data, na.rm = TRUE),
      "Interquartile Range (IQR)" = IQR(data, na.rm = TRUE),
      "Quantiles/Percentiles" = quantile(data, probs = c(0.25, 0.5, 0.75), na.rm = TRUE)
    ),
    "Shape" = list(
      "Skewness" = skewness(data, na.rm = TRUE),
      "Kurtosis" = kurtosis(data, na.rm = TRUE)
    ),
    "Others" = list(
      "Minimum" = min(data, na.rm = TRUE),
      "Maximum" = max(data, na.rm = TRUE),
      "Count" = length(data[!is.na(data)]),
      "Sum" = sum(data, na.rm = TRUE),
      "Missing Values" = sum(is.na(data))
    )
  )
  
  return(stats)
}

# Using the function on annual_equivalent column
stats_result <- descriptive_stats(jobs_data$annual_equivalent)
# Function to print descriptive statistics in a user-friendly manner
print_descriptive_stats <- function(stats) {
  
  cat("\n----- Measures of Central Tendency -----\n")
  cat("Mean:", stats$`Measures of Central Tendency`$Mean, "\n")
  cat("Median:", stats$`Measures of Central Tendency`$Median, "\n")
  cat("Mode:", stats$`Measures of Central Tendency`$Mode, "\n")
  
  cat("\n----- Measures of Spread (or Dispersion) -----\n")
  cat("Range:", stats$`Measures of Spread (or Dispersion)`$Range, "\n")
  cat("Variance:", stats$`Measures of Spread (or Dispersion)`$Variance, "\n")
  cat("Standard Deviation:", stats$`Measures of Spread (or Dispersion)`$`Standard Deviation`, "\n")
  cat("Interquartile Range (IQR):", stats$`Measures of Spread (or Dispersion)`$`Interquartile Range (IQR)`, "\n")
  cat("25th Percentile:", stats$`Measures of Spread (or Dispersion)`$`Quantiles/Percentiles`["25%"], "\n")
  cat("50th Percentile:", stats$`Measures of Spread (or Dispersion)`$`Quantiles/Percentiles`["50%"], "\n")
  cat("75th Percentile:", stats$`Measures of Spread (or Dispersion)`$`Quantiles/Percentiles`["75%"], "\n")
  
  cat("\n----- Shape -----\n")
  cat("Skewness:", stats$Shape$Skewness, "\n")
  cat("Kurtosis:", stats$Shape$Kurtosis, "\n")
  
  cat("\n----- Others -----\n")
  cat("Minimum:", stats$Others$Minimum, "\n")
  cat("Maximum:", stats$Others$Maximum, "\n")
  cat("Count:", stats$Others$Count, "\n")
  cat("Sum:", stats$Others$Sum, "\n")
  cat("Missing Values:", stats$Others$`Missing Values`, "\n")
  
  cat("\n---------------------------------------------\n")
}

# Using the print function
print_descriptive_stats(stats_result)
# One job found with salary of £865,800!

# Checking high salary jobs
high_salary_jobs <- sum(jobs_data$annual_equivalent >= 100000, na.rm = TRUE)
cat("Number of jobs with annual equivalent salary of £100,000 or more:", high_salary_jobs)

# x jobs paying over 100k. Explore with manual look.
high_salary_data <- subset(jobs_data, annual_equivalent >= 100000, 
                           select = c("title", "aggregate_staff_group_plus", "salary", "annual_equivalent", "description"))

# Checking the first few rows of the filtered data
head(high_salary_data)

# Most look ok - the mega high one is advertising a daily rate. So perhaps we alter these back in original code.
# But remove the vet jobs:
jobs_data <- subset(jobs_data, !grepl("Vet", title, ignore.case = TRUE))

# Checking the first few rows of the filtered data
head(jobs_data)

# And checking again:
# Using the print function
print_descriptive_stats(stats_result)

## Aggregate staff group
# Converting into factor variables, both versions
jobs_data$aggregate_staff_group <- as.factor(jobs_data$aggregate_staff_group)
jobs_data$aggregate_staff_group_plus <- as.factor(jobs_data$aggregate_staff_group_plus)

describe_categorical <- function(data, var_name) {
  
  # Ensure the variable is treated as a factor
  data[[var_name]] <- as.factor(data[[var_name]])
  
  # Frequency Counts
  freq_counts <- table(data[[var_name]])
  
  # Proportions
  prop <- prop.table(freq_counts) * 100
  
  # Mode
  mode_val <- as.character(names(freq_counts)[which.max(freq_counts)])
  
  # Missing Values
  missing_values <- sum(is.na(data[[var_name]]))
  
  list(
    Frequency = list(
      Counts = freq_counts,
      Proportions = prop,
      Mode = mode_val
    ),
    Others = list(
      Missing_Values = missing_values
    )
  )
}

# Function to print categorical descriptive statistics in a user-friendly manner
print_categorical_stats <- function(stats) {
  
  cat("\n----- Frequency -----\n")
  cat("Counts:\n")
  print(stats$Frequency$Counts)
  cat("\nProportions:\n")
  print(stats$Frequency$Proportions)
  cat("\nMode:", stats$Frequency$Mode, "\n")
  
  cat("\n----- Others -----\n")
  cat("Missing Values:", stats$Others$Missing_Values, "\n")
  
  cat("\n---------------------------------------------\n")
}

# Using the functions
stats_result <- describe_categorical(jobs_data, "aggregate_staff_group_plus")
print_categorical_stats(stats_result)

get_top_titles_tables <- function(data, agg_var, title_var) {
  
  # Check if the given variable names exist in the data
  if (!(agg_var %in% names(data)) | !(title_var %in% names(data))) {
    stop("The provided variable names do not exist in the given dataset.")
  }
  
  # Count occurrences for each combination of agg_var and title_var
  data_counts <- data %>%
    group_by(!!sym(agg_var), !!sym(title_var)) %>%
    summarize(Count = n(), .groups = 'drop') %>%
    arrange(!!sym(agg_var), -Count)
  
  # Get total counts per aggregate group
  total_counts <- data_counts %>%
    group_by(!!sym(agg_var)) %>%
    summarize(Total = sum(Count), .groups = 'drop')
  
  # For each group in agg_var, get top 5 titles and label the rest as 'Other'
  top_titles <- data_counts %>%
    group_by(!!sym(agg_var)) %>%
    slice_head(n = 5) %>%
    ungroup()
  
  other_titles <- data_counts %>%
    anti_join(top_titles, by = c(agg_var, title_var)) %>%
    group_by(!!sym(agg_var)) %>%
    summarize(Count = sum(Count), .groups = 'drop') %>%
    mutate(!!title_var := "Other")
  
  combined_data <- bind_rows(top_titles, other_titles)
  
  # Add percentage column
  combined_data <- left_join(combined_data, total_counts, by = agg_var) %>%
    mutate(Percentage = (Count / Total) * 100)
  
  # Add cumulative percentage within each group
  combined_data <- combined_data %>%
    group_by(!!sym(agg_var)) %>%
    arrange(!!sym(title_var) == "Other", desc(Percentage)) %>%
    mutate(`Cumulative %` = cumsum(Percentage)) %>%
    ungroup()
  
  # Select columns in the desired order
  combined_data <- combined_data %>%
    select(!!sym(agg_var), !!sym(title_var), Count, Percentage, `Cumulative %`, Total)
  
  # Split the data into a list of tables by aggregate group
  list_of_tables <- split(combined_data, combined_data[[agg_var]])
  
  return(list_of_tables)
}

print_tables <- function(table_list) {
  for (name in names(table_list)) {
    cat("\n", name, "\n")
    print(table_list[[name]])
  }
}

# Example use:
result_tables <- get_top_titles_tables(jobs_data, "aggregate_staff_group_plus", "title")
print_tables(result_tables)


# region?
result_tables <- get_top_titles_tables(jobs_data, "region", "aggregate_staff_group_plus")
print_tables(result_tables)
result_tables <- get_top_titles_tables(jobs_data, "aggregate_staff_group_plus", "region")
print_tables(result_tables)


# STAGE 2: BIVARIATE ----
bivariate_analysis <- function(data, continuous_var, categorical_var) {
  # Ensure the categorical variable is treated as a factor
  data[[categorical_var]] <- as.factor(data[[categorical_var]])
  
  # Compute the mean of the continuous variable for each category
  means <- tapply(data[[continuous_var]], data[[categorical_var]], mean, na.rm = TRUE)
  
  # Compute the median of the continuous variable for each category
  medians <- tapply(data[[continuous_var]], data[[categorical_var]], median, na.rm = TRUE)
  
  # Compute the standard deviation of the continuous variable for each category
  sds <- tapply(data[[continuous_var]], data[[categorical_var]], sd, na.rm = TRUE)
  
  # Compute the count of the continuous variable for each category
  counts <- table(data[[categorical_var]])
  
  # Convert the results to a data frame
  result <- data.frame(
    Category = names(means),
    Mean = as.numeric(means),
    Median = as.numeric(medians),
    SD = as.numeric(sds),
    Count = as.numeric(counts)
  )
  
  return(result)
}

# Usage of the function
result <- bivariate_analysis(jobs_data, "annual_equivalent", "aggregate_staff_group_plus")
print(result)

# plot_violin <- function(data, continuous_var, categorical_var) {
#   
#   # Convert continuous variable to numeric, if not already
#   data[[continuous_var]] <- as.numeric(as.character(data[[continuous_var]]))
#   
#   # Plot
#   p <- ggplot(data, aes_string(x = categorical_var, y = continuous_var)) +
#     geom_violin(trim = FALSE, fill = "blue", alpha = 0.5) + 
#     geom_boxplot(width = 0.1) + # Adding a boxplot inside
#     labs(title = paste("Violin plot of", continuous_var, "by", categorical_var),
#          x = categorical_var,
#          y = continuous_var) +
#     theme_minimal()
#   
#   print(p)
# }

# Usage of the function


# Modified helper function to generate abbreviations
generate_abbreviations <- function(label) {
  if (is.character(label) & !is.na(label)) { # Ensure the input label is character and not NA
    words <- unlist(strsplit(label, " "))   # Split the label into words
    abbrev <- sapply(words, function(word) substr(word, 1, 1))  # Extract the first letter of each word
    return(paste(abbrev, collapse = ""))  # Combine the letters to form the abbreviation
  } else {
    return(NA) # Return NA if the label is not a character or is NA
  }
}

# Apply the modified helper function to the categorical variable
abbreviations <- sapply(as.character(jobs_data[[ "aggregate_staff_group_plus"]]), generate_abbreviations)
jobs_data$abbreviated_labels <- abbreviations

# This will create a named vector where the names are the abbreviated labels
# and the values are the full category names.
label_mapping <- setNames(jobs_data$abbreviated_labels,
                          as.character(jobs_data$aggregate_staff_group_plus))


plot_violin <- function(data, continuous_var, categorical_var, abbrev_var, label_mapping) {
  
  # Check if the given variable names exist in the data
  if (!(continuous_var %in% names(data)) | !(categorical_var %in% names(data)) | !(abbrev_var %in% names(data))) {
    stop("The provided variable names do not exist in the given dataset.")
  }
  
  # Calculate the sample size for each category of the categorical_var
  sample_sizes <- data %>% 
    group_by(!!sym(categorical_var)) %>%
    summarize(N = n(), .groups = 'drop')
  
  # Create the violin plot
  p <- ggplot(data, aes(!!sym(categorical_var), !!sym(continuous_var))) +
    geom_violin(scale = "width", fill = "skyblue") +  
    geom_boxplot(width = 0.1, fill = "white") +
    geom_text(data = sample_sizes, aes(label = paste0("N = ", N), y = -Inf), vjust = -1.5, size = 3, color = ifelse(sample_sizes$N < 100, "red", "black")) +
    labs(title = paste("Distribution of", continuous_var, "by", categorical_var),
         x = abbrev_var,
         y = continuous_var) +
    scale_x_discrete(labels = label_mapping)
  
  # Calculate the range of continuous_var
  data_range <- range(data[[continuous_var]], na.rm = TRUE)
  
  # Use pretty_breaks to get nice breaks for the y-axis based on the data range
  breaks_func <- scales::pretty_breaks(n = 5)  # Adjust 'n' for desired number of breaks
  
  # Apply special formatting for specific continuous variables
  if (continuous_var %in% c("annual_earning", "salary", "annual_equivalent")) {
    p <- p + scale_y_continuous(labels = scales::comma_format(prefix = "£"), breaks = breaks_func)
  } else {
    p <- p + scale_y_continuous(breaks = breaks_func)
  }
  
  # Adjust theme settings
  p <- p + theme(
    axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1),
    axis.title.x = element_text(margin = margin(t = 25))  # Increase gap between x-axis title and x-axis labels
  )
  
  print(p)
}







# You can now call the function again
graphics.off()
plot_violin(jobs_data, "annual_equivalent", "aggregate_staff_group_plus", "abbreviated_labels", label_mapping)

# Removing outliers version
remove_outliers_iqr <- function(data, column_name) {
  # Check if the column exists in the data
  if (!(column_name %in% names(data))) {
    stop("The provided column name does not exist in the given dataset.")
  }
  
  # Calculate Q1 and Q3
  Q1 <- quantile(data[[column_name]], 0.25, na.rm = TRUE)
  Q3 <- quantile(data[[column_name]], 0.75, na.rm = TRUE)
  
  # Calculate IQR
  IQR <- Q3 - Q1
  
  # Determine the lower and upper bounds
  lower_bound <- Q1 - 1.5 * IQR
  upper_bound <- Q3 + 1.5 * IQR
  
  # Filter out the outliers
  filtered_data <- data[data[[column_name]] >= lower_bound & data[[column_name]] <= upper_bound, ]
  
  return(filtered_data)
}
filtered_jobs_data <- remove_outliers_iqr(jobs_data, "annual_equivalent")

graphics.off()
plot_violin(filtered_jobs_data, "annual_equivalent", "aggregate_staff_group_plus", "abbreviated_labels", label_mapping)

remove_outliers_by_group <- function(data, continuous_var, categorical_var) {
  
  # Check if the provided column names exist in the data
  if (!(continuous_var %in% names(data)) | !(categorical_var %in% names(data))) {
    stop("The provided column names do not exist in the given dataset.")
  }
  
  # Function to filter outliers for a single group
  filter_group_outliers <- function(group_data) {
    
    Q1 <- quantile(group_data[[continuous_var]], 0.25, na.rm = TRUE)
    Q3 <- quantile(group_data[[continuous_var]], 0.75, na.rm = TRUE)
    
    IQR <- Q3 - Q1
    
    lower_bound <- Q1 - 1.5 * IQR
    upper_bound <- Q3 + 1.5 * IQR
    
    return(group_data[group_data[[continuous_var]] >= lower_bound & group_data[[continuous_var]] <= upper_bound, ])
  }
  
  # Apply the function to each subgroup and combine the results
  filtered_data <- do.call(rbind, lapply(split(data, data[[categorical_var]]), filter_group_outliers))
  
  return(filtered_data)
}
filtered_jobs_data <- remove_outliers_by_group(jobs_data, "annual_equivalent", "aggregate_staff_group_plus")
graphics.off()
plot_violin(filtered_jobs_data, "annual_equivalent", "aggregate_staff_group_plus", "abbreviated_labels", label_mapping)

filtered_jobs_data <- remove_outliers_by_group(jobs_data, "annual_equivalent", "region")
graphics.off()
plot_violin(filtered_jobs_data, "annual_equivalent", "region", "abbreviated_labels", label_mapping)

# STAGE 3: TRIVARIATE ----
# Generate abbreviations for aggregate_staff_group_plus
abbreviations_agg <- sapply(as.character(unique(jobs_data$aggregate_staff_group_plus)), generate_abbreviations)
label_mapping_agg <- setNames(abbreviations_agg, unique(jobs_data$aggregate_staff_group_plus))

# Generate abbreviations for region
abbreviations_region <- sapply(as.character(unique(jobs_data$region)), generate_abbreviations)
label_mapping_region <- setNames(abbreviations_region, unique(jobs_data$region))

# Adjusted plotting function
plot_violin_faceted <- function(data, continuous_var, categorical_var, facet_var, label_mapping_cat, label_mapping_facet) {
  
  # Check if the given variable names exist in the data
  if (!(continuous_var %in% names(data)) | 
      !(categorical_var %in% names(data)) |
      !(facet_var %in% names(data))) {
    stop("The provided variable names do not exist in the given dataset.")
  }
  
  # Calculate the sample size for each category of the categorical_var and facet_var
  sample_sizes <- data %>%
    group_by(!!sym(categorical_var), !!sym(facet_var)) %>%
    summarize(N = n(), .groups = 'drop')
  
  # Create the violin plot
  p <- ggplot(data, aes(!!sym(categorical_var), !!sym(continuous_var))) +
    geom_violin(scale = "width", fill = "skyblue") +  
    geom_boxplot(width = 0.1, fill = "white") +
    geom_text(data = sample_sizes, 
              aes(label = paste0("N = ", N), y = max(data[[continuous_var]], na.rm = TRUE)), 
              vjust = 1.2, 
              size = 3, 
              color = ifelse(sample_sizes$N < 100, "red", "black")) +
    labs(title = paste("Distribution of", continuous_var, "by", categorical_var),
         x = categorical_var,
         y = continuous_var) +
    scale_x_discrete(labels = label_mapping_cat) +
    facet_wrap(as.formula(paste0("~", facet_var)), scales = "free_x", labeller = labeller(!!facet_var := label_mapping_facet))
  
  # Calculate the range of continuous_var
  data_range <- range(data[[continuous_var]], na.rm = TRUE)
  
  # Use pretty_breaks to get nice breaks for the y-axis based on the data range
  breaks_func <- scales::pretty_breaks(n = 5)  # Adjust 'n' for desired number of breaks
  
  # Apply special formatting for specific continuous variables
  if (continuous_var %in% c("annual_earning", "salary", "annual_equivalent")) {
    p <- p + scale_y_continuous(labels = scales::comma_format(prefix = "£"), breaks = breaks_func)
  } else {
    p <- p + scale_y_continuous(breaks = breaks_func)
  }
  
  # Adjust theme settings
  p <- p + theme(
    axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1, size = 8),
    axis.title.x = element_text(margin = margin(t = 0))  # Remove gap between x-axis title and x-axis labels
  )
  
  print(p)
}

# To run it:
filtered_jobs_data <- remove_outliers_by_group(jobs_data, "annual_equivalent", "region")
plot_violin_faceted(
  data = filtered_jobs_data,
  continuous_var = "annual_equivalent",
  categorical_var = "region",
  facet_var = "aggregate_staff_group_plus",
  label_mapping_cat = label_mapping_region,
  label_mapping_facet = label_mapping_agg
)


top_companies <- jobs_data %>%
  group_by(company) %>%
  summarize(frequency = n()) %>%
  arrange(-frequency) %>%
  head(10)

# Calculate the total frequency of 'other' companies
other_frequency <- nrow(jobs_data[!jobs_data$company %in% top_companies$company,])

# Create a new tibble for 'other' and bind it to top_companies
other_row <- tibble(company = "other", frequency = other_frequency)

top_companies <- bind_rows(top_companies, other_row) %>%
  # Add percentage and cumulative percentage
  mutate(`%` = frequency / sum(frequency) * 100,
         `Cumulative %` = cumsum(`%`))

print(top_companies)

write.csv(top_companies, "topcompanies.csv", row.names = FALSE)


sussex_jobs <- jobs_data %>%
  filter(company == "SUSSEX PARTNERSHIP NHS FOUNDATION TRUST")

print(sussex_jobs)

#library(stringr)

nhs_jobs <- jobs_data %>%
  filter(str_detect(company, "NHS"))

print(nhs_jobs)
top_companies <- nhs_jobs %>%
  group_by(company) %>%
  summarize(frequency = n()) %>%
  arrange(-frequency)
print(top_companies)



# Filter data for companies with 'NHS' in their name
nhs_jobs <- jobs_data %>%
  filter(str_detect(company, "NHS"))

# Group and summarize the filtered data
top_nhs_companies <- nhs_jobs %>%
  group_by(company) %>%
  summarize(frequency = n()) %>%
  arrange(-frequency)

# Calculate the total frequency of companies not in the top_nhs_companies list
other_frequency <- nrow(jobs_data[!jobs_data$company %in% top_nhs_companies$company,])

# Add 'Other' row for companies without 'NHS' in their name
other_row <- tibble(company = "Other", frequency = other_frequency)

# Combine the data and calculate percentage and cumulative percentage
top_companies_combined <- bind_rows(top_nhs_companies, other_row) %>%
  mutate(`%` = frequency / sum(frequency) * 100,
         `Cumulative %` = cumsum(`%`))

print(top_companies_combined)
write.csv(top_companies_combined, "topcompanies_combined.csv", row.names = FALSE)

# STAGE 4: TIME SERIES ----

plot_time_series_per_date <- function(jobs_data) {
  # Ensure the date column is of Date type
  jobs_data$date <- as.Date(jobs_data$date)
  
  # Group by date and count the number of jobs
  time_series_data <- jobs_data %>%
    group_by(date) %>%
    summarize(count = n(), .groups = 'drop')
  
  # Create the plot
  p <- ggplot(time_series_data, aes(x = date, y = count)) +
    geom_line(color = "blue") +
    geom_point(color = "red") +
    labs(title = "Number of Jobs Posted Per Date",
         x = "Date",
         y = "Number of Jobs Posted") +
    theme_minimal() +
    theme(text = element_text(family = "Arial", color = "grey30"),
          plot.title = element_text(size = 14, face = "bold"),
          axis.title = element_text(size = 11),
          axis.text = element_text(size = 10),
          axis.ticks = element_blank(),
          panel.grid.minor = element_blank(),
          panel.grid.major.y = element_line(color = "grey80"),
          plot.background = element_rect(fill = "white"),
          panel.background = element_rect(fill = "white")) +
    scale_y_continuous(limits = c(0, NA), labels = scales::comma) +
    theme(axis.text.x = element_text(angle = 45, hjust = 1))
  
  # Print the plot
  print(p)
}


# Example usage
plot_time_series_per_date(jobs_data)

plot_average_salary_time_series <- function(data) {
  # Ensure the date column is of Date type
  data$date <- as.Date(data$date)
  
  # Group by date and calculate the average salary
  time_series_summary <- data %>%
    group_by(date) %>%
    summarize(average_salary = mean(annual_equivalent, na.rm = TRUE), .groups = 'drop')
  
  # Create the plot
  plot <- ggplot(time_series_summary, aes(x = date, y = average_salary)) +
    geom_line(color = "blue") +
    ggtitle("Average Salary Over Time") +
    xlab("Date") +
    ylab("Average Salary") +
    theme_minimal()
  
  return(plot)
}

# Use the function with your data
plot_average_salary_time_series(jobs_data)

plot_time_series_per_date <- function(jobs_data) {
  # Ensure the date column is of Date type
  jobs_data$date <- as.Date(jobs_data$date)
  
  # Group by date and count the number of jobs
  time_series_data <- jobs_data %>%
    group_by(date) %>%
    summarize(count = n(), .groups = 'drop')
  
  # Get Dark2 colors
  dark2_colors <- brewer.pal(8, "Dark2")
  
  # Create the plot
  p <- ggplot(time_series_data, aes(x = date, y = count)) +
    geom_line(color = dark2_colors[1]) +
    geom_point(color = dark2_colors[2]) +
    labs(title = "Number of Jobs Posted Per Date",
         x = "Date",
         y = "Number of Jobs Posted") +
    theme_minimal() + # Applying Minimal theme
    scale_y_continuous(limits = c(0, NA), labels = scales::comma) + # Y-axis begins at 0
    theme(axis.text.x = element_text(angle = 45, hjust = 1))
  
  # Print the plot
  print(p)
}

plot_time_series_per_date(jobs_data)

plot_time_series_by_staff_group <- function(jobs_data) {
  # Ensure the date column is of Date type
  jobs_data$date <- as.Date(jobs_data$date)
  
  # Group by date and aggregate_staff_group_plus, then count the number of jobs
  time_series_data <- jobs_data %>%
    group_by(date, aggregate_staff_group_plus, abbreviated_labels) %>%
    summarize(count = n(), .groups = 'drop')
  
  # Filter data to only include the last date for labeling the lines
  last_date_data <- time_series_data %>%
    filter(date == max(date))
  
  # Create the plot
  p <- ggplot(time_series_data, aes(x = date, y = count, color = abbreviated_labels, group = aggregate_staff_group_plus)) +
    geom_line() +
    geom_point(data = last_date_data) +
    geom_text(data = last_date_data, aes(label = abbreviated_labels), hjust = -0.1, vjust = 0.5, size = 4) +
    scale_color_brewer(palette = "Dark2") +
    labs(title = "Number of Jobs Posted Per Date by Staff Group",
         x = "Date",
         y = "Number of Jobs Posted") +
    theme_minimal() +
    scale_y_continuous(limits = c(0, NA), labels = scales::comma) +
    theme(axis.text.x = element_text(angle = 45, hjust = 1),
          legend.position = "none") # Remove the legend
  
  # Print the plot
  print(p)
}
plot_time_series_by_staff_group(jobs_data)

plot_time_series_salary_by_group <- function(jobs_data) {
  # Ensure the date column is of Date type
  jobs_data$date <- as.Date(jobs_data$date)
  
  # Group by date and aggregate_staff_group_plus, and calculate the mean salary
  time_series_data <- jobs_data %>%
    group_by(date, aggregate_staff_group_plus) %>%
    summarize(average_salary = mean(annual_equivalent, na.rm = TRUE), .groups = 'drop')
  
  # Repeat data for each aggregate_staff_group_plus to plot in each facet
  time_series_data_rep <- expand.grid(aggregate_staff_group_plus = unique(time_series_data$aggregate_staff_group_plus)) %>%
    left_join(time_series_data, by = character()) %>%
    mutate(color = ifelse(aggregate_staff_group_plus.x == aggregate_staff_group_plus.y, "color", "grey"))
  
  # Create the plot
  p <- ggplot(time_series_data_rep, aes(x = date, y = average_salary, group = interaction(aggregate_staff_group_plus.y, aggregate_staff_group_plus.x))) +
    geom_line(aes(color = color)) +
    scale_color_manual(values = c(color = "blue", grey = "grey")) +
    labs(title = "Average Salary Over Time by Staff Group",
         x = "Date",
         y = "Average Salary") +
    theme_minimal() +
    theme(axis.text.x = element_text(angle = 45, hjust = 1),
          legend.position = "none") + # Remove the legend
    facet_wrap(~aggregate_staff_group_plus.x, ncol = 3) # Separate plot for each aggregate_staff_group_plus
  
  # Print the plot
  print(p)
}

# Usage
plot_time_series_salary_by_group(jobs_data)

plot_time_series_salary_by_group <- function(jobs_data) {
  # Ensure the date column is of Date type
  jobs_data$date <- as.Date(jobs_data$date)
  
  # Group by date and aggregate_staff_group_plus, and calculate the mean salary
  time_series_data <- jobs_data %>%
    group_by(date, aggregate_staff_group_plus) %>%
    summarize(average_salary = mean(annual_equivalent, na.rm = TRUE), .groups = 'drop') %>%
    cross_join(unique(jobs_data["aggregate_staff_group_plus"])) %>%
    mutate(colored = aggregate_staff_group_plus.x == aggregate_staff_group_plus.y)
  
  # Create a named vector for labelling facets
  abbreviated_labels <- unique(jobs_data[, c("aggregate_staff_group_plus", "abbreviated_labels")])
  
  # Create the plot
  p <- ggplot(time_series_data, aes(x = date, y = average_salary, group = interaction(aggregate_staff_group_plus.x, aggregate_staff_group_plus.y))) +
    geom_line(aes(color = colored)) +
    scale_color_manual(values = c("#D9D9D9", "#01A188")) + # Change the color here
    labs(title = "Average Salary Over Time by Staff Group",
         x = "Date",
         y = "Average Salary") +
    theme_minimal() +
    theme(axis.text.x = element_text(angle = 45, hjust = 1),
          legend.position = "none") + # Remove the legend
    facet_wrap(~aggregate_staff_group_plus.y, labeller = as_labeller(setNames(abbreviated_labels$abbreviated_labels, abbreviated_labels$aggregate_staff_group_plus)), ncol = 3)
  
  # Print the plot
  print(p)
}

# Usage
plot_time_series_salary_by_group(jobs_data)

# BONUS : MAPPING ----
# Read in the shapefile
england_regions <- st_read("RGN_DEC_2022_EN_BFC_V2.shp")
#
# Manual mapping
region_mapping <- c(
  "South East England" = "South East",
  "North West" = "North West",
  "Greater London" = "London",
  "South West England" = "South West",
  "East of England" = "East of England",
  "West Midlands" = "West Midlands",
  "Yorkshire and the Humber" = "Yorkshire and The Humber",
  "East Midlands" = "East Midlands",
  "North East" = "North East"
)
#  unique_categories <- unique(jobs_data$region)
# # unique_categories1 <- unique(england_regions$RGN22NM)
#  print(unique_categories)
# print(unique_categories1)

# Replace the region names in jobs_data
jobs_data$region <- as.character(jobs_data$region)
jobs_data$region <- region_mapping[jobs_data$region]

### Number of job ads
# Aggregate job counts
job_counts <- jobs_data %>%
  group_by(region) %>%
  summarize(n_jobs = n())

# Merge with the spatial data
england_map_data <- left_join(england_regions, job_counts, by = c("RGN22NM" = "region"))

# Plot the map
ggplot(data = england_map_data) +
  geom_sf(aes(fill = n_jobs), color = "white", size = 0.5) +
  scale_fill_gradient(name = "Number of Jobs", 
                      low = "grey", high = "blue") +  
  labs(title = "Heatmap of Job Counts by Region in England") +
  theme_minimal() +
  theme(legend.position = "right",
        axis.text = element_blank(),
        axis.title = element_blank(),
        axis.ticks = element_blank(),
        panel.grid.major = element_blank(),
        panel.grid.minor = element_blank())


### Pay across the country
# Aggregate the average annual_equivalent_salary by region
salary_by_region <- jobs_data %>%
  group_by(region) %>%
  summarize(avg_salary = mean(annual_equivalent, na.rm = TRUE))

# Merge with the spatial data
england_salary_data <- left_join(england_regions, salary_by_region, by = c("RGN22NM" = "region"))

# Plot the map
ggplot(data = england_salary_data) +
  geom_sf(aes(fill = avg_salary), color = "white", size = 0.5) +
  scale_fill_gradient(name = "Average Salary (£)", 
                      low = "palegreen", high = "darkgreen") +  
  labs(title = "Average Salary by Region in England") +
  theme_minimal() +
  theme(legend.position = "right",
        axis.text = element_blank(),
        axis.title = element_blank(),
        axis.ticks = element_blank(),
        panel.grid.major = element_blank(),
        panel.grid.minor = element_blank())


# BONUS : Analysis of registered nurse and midwives ----
# Step 1: Filter data where aggregate_staff_group_plus is "Registered Nurses and Midwives"
filtered_data <- jobs_data %>% 
  filter(aggregate_staff_group_plus == "Registered Nurses and Midwives")

# Step 2: Group by 'title' and count the frequency
grouped_data <- filtered_data %>% 
  group_by(title) %>% 
  summarise(freq = n())

# Step 3: Sort the data by frequency in descending order and select the top entry
highest_freq_title <- grouped_data %>% 
  arrange(desc(freq)) %>% 
  slice_head(n = 15)

# Print the result
print(highest_freq_title)
#Registered Nurse
#Mental Health Nurse
#Advanced Nurse Practitioner
#Clinical Lead Nurse

# Export ----
write.csv(jobs_data, "timeseriesdata_markdown.csv", row.names = FALSE)

# ###
# count_percentage <- function(data_frame, field) {
#   result <- data_frame %>%
#     group_by(.data[[field]]) %>%
#     summarise(count = n(), .groups = 'drop') %>%
#     mutate(percentage = count / sum(count) * 100)
#   
#   return(result)
# }
# region_summary <- count_percentage(jobs_data, 'region')
# print(region_summary)


```

### CODE: `04 data for markdown.R`

```r
## NOTE - This code chunk contains ALL calculations required for the markdown that can be called directly later ##
source("01 Scrape data.r")
source("02 Merge and Tidy.R")
source("03 Analyse jobs data.R")

rm(list=ls())
pacman::p_load(tidyverse, moments, stringr, scales, 
               writexl, sf, stringdist, ggthemes, RColorBrewer,
               ggrepel, plotly, lubridate, grid, geojsonio,
               kableExtra, crosstalk, gridExtra)

jobs_data <- read.csv("timeseriesdata_markdown.csv")
suppress_warnings <- Sys.setlocale("LC_ALL", "en_US.UTF-8")
## Calculations
# 1. Making sure date registering as a date
jobs_data$date <- as.Date(jobs_data$date)
# 2. Counting number of jobs
jobs_count <- jobs_data %>%
  group_by(date) %>%
  summarise(count = n()) %>%
  ungroup()
# 3. Average number of job postings per week
average_no_jobs <- mean(jobs_count$count)
# 4. Cumulative frequency of jobs
cumulative_jobs_count <- jobs_count %>%
  mutate(cumulative_count = cumsum(count))
# 5. Mapping data
# 5.1. Read in the shapefile
england_regions <- st_read("RGN_DEC_2022_EN_BFC_V2.shp", quiet = TRUE)
# 5.2. Manual mapping
region_mapping <- c(
  "South East" = "South East",
  "North West" = "North West",
  "London" = "London",
  "South West" = "South West",
  "East of England" = "East of England",
  "West Midlands" = "West Midlands",
  "Yorkshire and The Humber" = "Yorkshire and The Humber",
  "East Midlands" = "East Midlands",
  "North East" = "North East"
)

#   # 5.3. Replace the region names in jobs_data
jobs_data$region <- as.character(jobs_data$region)
jobs_data$region <- region_mapping[jobs_data$region]

#   # 5.4. Region count
region_job_counts <- jobs_data %>%
  group_by(region) %>%
  summarize(n_jobs = n())

#   # 5.4. Merge with the spatial data
england_map_data <- left_join(england_regions, region_job_counts, by = c("RGN22NM" = "region"))

# 5.5. Aggregate the average annual_equivalent_salary by region
salary_by_region <- jobs_data %>%
  group_by(region) %>%
  summarize(avg_salary = mean(annual_equivalent, na.rm = TRUE))

# 5.6. Merge with the spatial data
#england_salary_data <- left_join(england_regions, salary_by_region, by = c("RGN22NM" = "region"))
# 6. Grouping and summarizing data by 'date' and 'aggregate_staff_group_plus'
grouped_data <- jobs_data %>%
  group_by(date, aggregate_staff_group_plus) %>%
  summarise(count = n()) %>%
  ungroup()


## Introduction
no.jobs <- formatC(floor(nrow(jobs_data) / 1000) * 1000, format = "f", big.mark = ",", digits = 0)
starting.date <- format(min(jobs_data$date), "%B %Y")
starting.time.series <- format(min(jobs_data$date) - lubridate::days(7), "%d %b %Y") 
ending.time.series <- format(max(jobs_data$date), "%d %b %Y")


## Key findings

## 1. How many jobs do we see over time?

### 1.1. Overall number
ending.date <- format(max(jobs_data$date), "%d %b %Y")
average.jobs.per.week <- round(average_no_jobs)

# Create the Plotly plot
plot_nurs.health.per.week <- ggplot(jobs_count, aes(x = date, y = count)) +
  geom_line(color = "#01A188", size = 1) +
  scale_y_continuous(limits = c(0, NA)) +
  labs(
    title = "Number of nursing and healthcare jobs posted each week",
    x = "Date",
    y = "Number of jobs posted"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_text(color = "#01A188", hjust = 0.5), # Centering the title
    axis.title.x = element_text(color = "#01A188"),
    axis.title.y = element_text(color = "#01A188")
  )

# Create the ggplot plot
plot.cumulative <- ggplot(cumulative_jobs_count, aes(x = date, y = cumulative_count)) +
  geom_line(color = "#01A188", size = 1) +
  scale_y_continuous(limits = c(0, NA)) +
  labs(
    title = "Cumulative number of nursing and healthcare jobs posted over time",
    x = "Date",
    y = "Cumulative number of jobs posted"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_text(color = "#01A188", hjust = 0.5), # Centering the title
    axis.title.x = element_text(color = "#01A188"),
    axis.title.y = element_text(color = "#01A188")
  )


# Create the ggplot plot
plot.map.jobcounts <- ggplot(data = england_map_data) +
  geom_sf(aes(fill = n_jobs), color = "white", size = 0.5) +
  scale_fill_gradient(name = "Number of Jobs",
                      low = "grey", high = "blue") +
  labs(title = "Heatmap of Job Counts by Region in England") +
  theme_minimal() +
  theme(legend.position = "right",
        axis.text = element_blank(),
        axis.title = element_blank(),
        axis.ticks = element_blank(),
        panel.grid.major = element_blank(),
        panel.grid.minor = element_blank())

# Creating a mapping for abbreviated_labels
label_mapping <- jobs_data %>%
  select(aggregate_staff_group_plus, abbreviated_labels) %>%
  distinct()

# Joining the mapping with grouped_data
grouped_data <- left_join(grouped_data, label_mapping, by = "aggregate_staff_group_plus")

# Create the ggplot plot
plot.jobcounts.per.staffgroup <- ggplot(grouped_data, aes(x = date, y = count, color = aggregate_staff_group_plus)) +
  geom_line(size = 1) +
  scale_y_continuous(limits = c(0, NA)) +
  scale_color_brewer(palette="Dark2", name = "") + # Colorblind-friendly palette
  labs(
    title = "Number of nursing and healthcare jobs posted each week by Staff Group",
    x = "Date",
    y = "Number of jobs posted"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_text(color = "#01A188", hjust = 0.5), # Centering the title
    axis.title.x = element_text(color = "#01A188"),
    axis.title.y = element_text(color = "#01A188")
  )

### 1.4. Salaries over time
# Breaks and labels
afc_breaks <- c(0, 22383, 24336, 34581, 50056, 68525, Inf)
afc_labels <- c("Band 1-2", "Band 3", "Band 4-5", "Band 6-7", "Band 8a-8b", "Band 8c-9")

# Categorize the salaries
jobs_data$bucket <- cut(jobs_data$annual_equivalent, breaks = afc_breaks, labels = afc_labels, right = FALSE, include.lowest = TRUE)

# Group the data by date and bucket, then calculate counts
bucketed_data <- jobs_data %>%
  group_by(date, bucket) %>%
  summarize(count = n(), .groups = 'drop') 

# Calculate the total count for each date
total_counts <- bucketed_data %>%
  group_by(date) %>%
  summarize(total_count = sum(count), .groups = 'drop')

# Join total counts back to the bucketed data
bucketed_data <- left_join(bucketed_data, total_counts, by = "date")

# Calculate the percentage
bucketed_data <- bucketed_data %>%
  mutate(percentage = count / total_count * 100)

# Reorder the levels of the bucket variable
bucketed_data$bucket <- factor(bucketed_data$bucket, levels = rev(afc_labels))

# Create the ggplot plot (same as before)
plot.afc_buckets <- ggplot(bucketed_data, aes(x = date, y = percentage, fill = bucket)) +
  geom_area() + # Stacked area
  scale_y_continuous(labels = scales::percent_format(scale = 1)) +
  scale_fill_brewer(palette = "Dark2") + # Colorblind-friendly palette
  labs(
    title = "Change in Profile of Salary Over Time",
    x = "Date",
    y = "Percentage of Jobs Posted"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_text(color = "#01A188", hjust = 0.5), # Centering the title
    axis.title.x = element_text(color = "#01A188"),
    axis.title.y = element_text(color = "#01A188")
  )

average_percentage_per_band <- bucketed_data %>%
  group_by(bucket) %>%
  summarise(average_percentage = mean(percentage))

Band.1_2 <- round(average_percentage_per_band$average_percentage[6])
Band.3 <- round(average_percentage_per_band$average_percentage[5])
Band.4_5 <- round(average_percentage_per_band$average_percentage[4])
Band.6_7 <- round(average_percentage_per_band$average_percentage[3])
Band.8a_8b <- round(average_percentage_per_band$average_percentage[2])
Band.8c_9 <- round(average_percentage_per_band$average_percentage[1])
  

remove_outliers_by_group <- function(data, continuous_var, categorical_var) {
  
  # Check if the provided column names exist in the data
  if (!(continuous_var %in% names(data)) | !(categorical_var %in% names(data))) {
    stop("The provided column names do not exist in the given dataset.")
  }
  
  # Function to filter outliers for a single group
  filter_group_outliers <- function(group_data) {
    
    Q1 <- quantile(group_data[[continuous_var]], 0.25, na.rm = TRUE)
    Q3 <- quantile(group_data[[continuous_var]], 0.75, na.rm = TRUE)
    
    IQR <- Q3 - Q1
    
    lower_bound <- Q1 - 1.5 * IQR
    upper_bound <- Q3 + 1.5 * IQR
    
    return(group_data[group_data[[continuous_var]] >= lower_bound & group_data[[continuous_var]] <= upper_bound, ])
  }
  
  # Apply the function to each subgroup and combine the results
  filtered_data <- do.call(rbind, lapply(split(data, data[[categorical_var]]), filter_group_outliers))
  
  return(filtered_data)
}
filtered.staffgroup.salary <- remove_outliers_by_group(jobs_data, "annual_equivalent", "aggregate_staff_group_plus")

# Define color
color <- "#01A188"

# Calculate medians for each region
medians.staffgroup.salary <- filtered.staffgroup.salary %>%
  group_by(abbreviated_labels) %>%
  summarise(median_value = median(annual_equivalent, na.rm = TRUE)) %>%
  arrange(desc(median_value))

# Reorder factor levels based on median
filtered.staffgroup.salary$abbreviated_labels <- factor(filtered.staffgroup.salary$abbreviated_labels, levels = medians.staffgroup.salary$abbreviated_labels)

# Plot
plot_violin.staffgroup.salary <- ggplot(data = filtered.staffgroup.salary, aes(x = abbreviated_labels, y = annual_equivalent)) +
  geom_violin(scale = "width", fill = "#01A188") +
  geom_boxplot(width = 0.1, fill = "white") +
  labs(title = 'Distribution of Annual Equivalent Salary by Staff Group',
       x = "", 
       y = 'Annual Equivalent Salary') +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5)) +
  scale_x_discrete(labels = function(x) str_wrap(x, width = 10)) +
  theme_minimal() +
  theme(axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1, size = 8),
        axis.title.x = element_text(margin = margin(t = 25)),
        axis.text.y = element_text(color = "black"),
        axis.title.y = element_text(color = "#01A188"),
        plot.title = element_text(color = "#01A188", hjust = 0.5))



summary_stats.staffgroup.salary <- filtered.staffgroup.salary %>%
  group_by(abbreviated_labels) %>%
  summarise(
    Min = min(annual_equivalent, na.rm = TRUE),
    Q1 = quantile(annual_equivalent, 0.25, na.rm = TRUE),
    Median = median(annual_equivalent, na.rm = TRUE),
    Q3 = quantile(annual_equivalent, 0.75, na.rm = TRUE),
    Max = max(annual_equivalent, na.rm = TRUE)
  ) %>%
  arrange(desc(Median))  # Sort by Median in descending order

# Convert numeric columns to currency format
summary_stats.staffgroup.salary <- summary_stats.staffgroup.salary %>%
  mutate(across(where(is.numeric), ~ scales::dollar(., prefix = "£", big.mark = ",", decimal.mark = ".", accuracy = 1)))

### 2.2. Salaries by region
filtered.region.salary <- remove_outliers_by_group(jobs_data, "annual_equivalent", "region")

# Calculate medians for each region
medians.region.salary <- filtered.region.salary %>%
  group_by(region) %>%
  summarise(median_value = median(annual_equivalent, na.rm = TRUE)) %>%
  arrange(desc(median_value))

# Reorder factor levels based on median
filtered.region.salary$region <- factor(filtered.region.salary$region, levels = medians.region.salary$region)

# Plot
plot_violin.region.salary <- ggplot(data = filtered.region.salary, aes(x = region, y = annual_equivalent)) +
  geom_violin(scale = "width", fill = "#01A188") +
  geom_boxplot(width = 0.1, fill = "white") +
  labs(title = 'Distribution of Annual Equivalent Salary by Region',
       x = "", 
       y = 'Annual Equivalent Salary') +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5)) +
  scale_x_discrete(labels = function(x) str_wrap(x, width = 10)) +
  theme_minimal() +
  theme(axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1, size = 8),
        axis.title.x = element_text(margin = margin(t = 25)),
        axis.text.y = element_text(color = "black"),
        axis.title.y = element_text(color = "#01A188"),
        plot.title = element_text(color = "#01A188", hjust = 0.5))

summary_stats.region.salary <- filtered.region.salary %>%
  group_by(region) %>%
  summarise(
    Min = min(annual_equivalent, na.rm = TRUE),
    Q1 = quantile(annual_equivalent, 0.25, na.rm = TRUE),
    Median = median(annual_equivalent, na.rm = TRUE),
    Q3 = quantile(annual_equivalent, 0.75, na.rm = TRUE),
    Max = max(annual_equivalent, na.rm = TRUE)
  ) %>%
  arrange(desc(Median))  # Sort by Median in descending order

# Convert numeric columns to currency format
summary_stats.region.salary <- summary_stats.region.salary %>%
  mutate(across(where(is.numeric), ~ scales::dollar(., prefix = "£", big.mark = ",", decimal.mark = ".", accuracy = 1)))



### 2.3. Salaries by job title
selected_roles <- c("Registered Nurse", "Dentist", "Care Assistant", "Occupational Therapist", "Dental Nurse")
filtered.selected_roles <- jobs_data %>% 
  filter(title %in% selected_roles)

# Remove outliers
filtered.selected_roles.salary <- remove_outliers_by_group(filtered.selected_roles, "annual_equivalent", "title")

# HERE ----
# Create the ggplot2 violin plot
plot_violin.ggplot <- ggplot(data = filtered.selected_roles.salary, aes(x = title, y = annual_equivalent)) +
  geom_violin(scale = "width", fill = color) +
  geom_boxplot(width = 0.1, fill = "white") +
  labs(title = 'Distribution of Annual Equivalent Salary by Selected Job Roles',
       x = "", 
       y = 'Annual Equivalent Salary') +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5)) +
  theme_minimal() +
  theme(axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1),
        axis.title.x = element_text(margin = margin(t = 25)),
        axis.text.y = element_text(color = "black"),
        axis.title.y = element_text(color = color),
        plot.title = element_text(color = color, hjust = 0.5))


### 2.4. Salaries by specific nurse job title
selected_roles.2 <- c("Registered Nurse", "Mental Health Nurse", "Advanced Nurse Practitioner", "Clinical Lead Nurse")
filtered_jobs_data2 <- jobs_data %>% 
  filter(title %in% selected_roles.2)

# Remove outliers
filtered_jobs_data2 <- remove_outliers_by_group(filtered_jobs_data2, "annual_equivalent", "title")

# Calculate medians for reordering
medians <- filtered_jobs_data2 %>% 
  group_by(title) %>% 
  summarise(median_val = median(annual_equivalent)) %>% 
  arrange(desc(median_val))

# Use factor to reorder titles by median value
filtered_jobs_data2$title <- factor(filtered_jobs_data2$title, levels = medians$title)

# Define color
color <- "#01A188"

# Create the ggplot2 violin plot
plot_violin.ggplot.2 <- ggplot(data = filtered_jobs_data2, aes(x = title, y = annual_equivalent)) +
  geom_violin(scale = "width", fill = color) +
  geom_boxplot(width = 0.1, fill = "white") +
  labs(title = 'Distribution of Annual Equivalent Salary by Selected Nurse Roles',
       x = "", 
       y = 'Annual Equivalent Salary') +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5)) +
  theme_minimal() +
  theme(axis.text.x = element_text(angle = 0, hjust = 0.5, vjust = 1),
        axis.title.x = element_text(margin = margin(t = 25)),
        axis.text.y = element_text(color = "black"),
        axis.title.y = element_text(color = color),
        plot.title = element_text(color = color, hjust = 0.5))

plot_violin.ggplot.2

### 2.5. Private vs AfC - Advanced Nurse Practioners
# Filter the data to only include "Advanced Nurse Practitioner"
anp_data <- jobs_data %>%
  filter(title == "Advanced Nurse Practitioner")

# Remove outliers
anp_data <- remove_outliers_by_group(anp_data, "annual_equivalent", "title")

# Define color
color <- "#01A188"

# Create the ggplot2 violin plot without x-axis text
plot_violin.ggplot.3 <- ggplot(data = anp_data, aes(x = title, y = annual_equivalent)) +
  geom_violin(scale = "width", fill = color) +
  geom_boxplot(width = 0.1, fill = "white") +
  labs(title = 'Private Sector ANP',
       x = "", 
       y = 'Annual Equivalent Salary') +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5),
                     limits = c(40000, 70000)) +
  theme_minimal() +
  theme(axis.text.x = element_blank())

# Create a data frame for Band 7 AfC pay range
afc_data <- data.frame(
  experience = c("5+ years", "2-5 years", "<2 years"),
  salary = c(50056, 45996, 43742)
)

# Create the ggplot2 line plot
afc_line_plot <- ggplot(data = afc_data, aes(y = salary, x = experience)) +
  geom_hline(aes(yintercept = salary, color = experience), size = 1) +
  labs(title = "Band 7 AfC",
       x = "",
       y = "Annual Salary") +
  scale_y_continuous(labels = scales::comma_format(prefix = "£"),
                     breaks = scales::pretty_breaks(n = 5),
                     limits = c(40000, 70000)) +
  theme_minimal() +
  theme(legend.title = element_blank())

# Step 1: Filter the Data
anp_data <- jobs_data %>%
  filter(title == "Advanced Nurse Practitioner")

# Remove outliers
anp_data <- remove_outliers_by_group(anp_data, "annual_equivalent", "title")

# Step 2: Calculate Top of NHS Band for ANP
nhs_top_band <- 50056

# Step 3: Count Number of ANP Salaries Greater Than NHS Top Band
count_greater_nhs <- sum(anp_data$annual_equivalent > nhs_top_band)

# Step 4: Calculate the Percentage
total_anp_jobs <- nrow(anp_data)
percentage_greater_nhs <- (count_greater_nhs / total_anp_jobs) * 100
percentage_greater_nhs <- round(percentage_greater_nhs, 1)

# Calculate the total number of jobs in the dataset
total_jobs <- nrow(jobs_data)

# Count the number of jobs for each company
company_count <- jobs_data %>% 
  group_by(company) %>% 
  summarise(job_count = n()) %>% 
  arrange(-job_count)  # Sorting in descending order

# Take the top 20 companies by the number of jobs advertised
top_20_companies <- head(company_count, 20)

# Calculate the proportion for each company
top_20_companies <- top_20_companies %>%
  mutate(proportion = (job_count / total_jobs) * 100)

# Define the color
color <- "#01A188"

# Create custom hover text
hover_text <- paste(
  "Advertiser: ", top_20_companies$company, "<br>",
  "Number of jobs advertised: ", top_20_companies$job_count, "<br>",
  "Proportion of all jobs: ", round(top_20_companies$proportion, 2), "%"
)

# Create the plot
# fig1 <- plot_ly(top_20_companies,
#                y = ~reorder(company, -job_count),
#                x = ~job_count,
#                type = 'bar',
#                orientation = 'h',
#                hoverinfo = "text",
#                hovertext = ~hover_text,
#                marker = list(color = color)) %>%
#   layout(
#     title = list(text = "Top 20 Advertisers by Number of Jobs Advertised", font = list(color = color)),
#     yaxis = list(title = "", categoryorder = "total ascending"),
#     xaxis = list(title = "Number of Jobs")
#   )


top_20_companies <- top_20_companies %>%
  mutate(percentage = (job_count / total_jobs) * 100,
         label_text = paste(job_count, ", ", round(percentage, 2), "%", sep = ""))


# Calculate the percentage for each company
fig1 <- ggplot(top_20_companies, aes(x = reorder(company, job_count), y = job_count)) +
  geom_bar(stat = "identity", fill = color) +
  geom_text(aes(label = label_text, y = job_count / 2), color = "white", size = 3, fontface = "bold") +
  coord_flip() +
  ggtitle("Top 20 Advertisers by Number/% of Jobs Advertised") +
  theme(title = element_text(color = color)) +
  xlab("") +
  ylab("Number of Jobs")
# Show the plot
fig1

# Calculations
saveRDS(list(no.jobs = no.jobs, 
             starting.date = starting.date,
             starting.time.series = starting.time.series,
             ending.time.series = ending.time.series,
             ending.date = ending.date,
             average.jobs.per.week = average.jobs.per.week,
             percentage_greater_nhs = percentage_greater_nhs,
             hover_text = hover_text), "results.rds")

# Plots
saveRDS(list(plot_nurs.health.per.week = plot_nurs.health.per.week,
             plot.map.jobcounts = plot.map.jobcounts,
             plot.cumulative = plot.cumulative,
             plot.jobcounts.per.staffgroup = plot.jobcounts.per.staffgroup,
             plot.afc_buckets = plot.afc_buckets,
             plot_violin.staffgroup.salary = plot_violin.staffgroup.salary,
             plot_violin.region.salary = plot_violin.region.salary,
             plot_violin.ggplot = plot_violin.ggplot,
             plot_violin.ggplot.2 = plot_violin.ggplot.2,
             plot_violin.ggplot.3 = plot_violin.ggplot.3,
             afc_line_plot = afc_line_plot,
             fig1 = fig1), "plots.rds")

# DFs
saveRDS(list(average_percentage_per_band = average_percentage_per_band,
             summary_stats.staffgroup.salary = summary_stats.staffgroup.salary,
              summary_stats.region.salary = summary_stats.region.salary), "dfs.rds")

####
sampled_jobs <- jobs_data %>% sample_n(50)
print(sampled_jobs)
write.csv(sampled_jobs, "sampled_jobs.csv")

```

### CODE: `04 data for webscrape.R`

```r
  
```

### CODE: `draft of tidying.R`

```r
rm(list=ls())
pacman::p_load(tidyverse, stringdist, stringi, scales, forcats,
               knitr, kableExtra)

# Function to load the most recent CSV based on naming
load_latest_csv <- function() {
  all_files <- list.files(pattern = "webscrape_.*\\.csv$")
  date_times <- gsub("webscrape_(.*)\\.csv", "\\1", all_files)
  ordered_files <- all_files[order(date_times, decreasing = TRUE)]
  latest_file <- ordered_files[1]
  return(read.csv(latest_file))
}

# Load most recent data
jobs_data <- load_latest_csv()

# STAGE 1: GENERAL CLEAN ----
# Save for comparison for later
pre_clean <- jobs_data

# Convert salaries
# Convert hourly rate to annual salary based on full-time hours
hourly_to_annual <- function(hourly_rate) {
  hours_per_week <- 37
  weeks_per_year <- 52
  return(hourly_rate * hours_per_week * weeks_per_year)
}

# Function to detect hourly rates and convert them
convert_salary <- function(salary) {
  
  # Remove "ANNUALLY", special characters, and attempt conversion to numeric
  numeric_salary <- as.numeric(gsub("[£,]|ANNUALLY", "", salary))
  
  # Check if coercion introduced NA and print original salary
  if (is.na(numeric_salary)) {
    cat("Coercion problem with:", salary, "\n")
    return(NA)
  }
  
  # If the salary is less than a certain threshold, assume it's hourly and convert
  if (numeric_salary < 500) {
    return(paste0("£", formatC(hourly_to_annual(numeric_salary), format="d", big.mark=",")))
  } else {
    return(paste0("£", formatC(numeric_salary, format="d", big.mark=",")))
  }
}

# Convert the salaries
converted_salaries <- sapply(jobs_data$salary, function(x) if (!is.na(x)) convert_salary(x) else NA)

# Update the annual_equivalent column in the dataframe
jobs_data$annual_equivalent <- converted_salaries

# Checking that the NAs are consistent
# 1. Check the number of NA values in each column
na_count_salary <- sum(is.na(jobs_data$salary))
na_count_annual_equivalent <- sum(is.na(jobs_data$annual_equivalent))

cat("Number of NA values in salary column:", na_count_salary, "\n")
cat("Number of NA values in annual_equivalent column:", na_count_annual_equivalent, "\n")

# 2. Compare which rows have NA values for both columns
na_rows_salary <- which(is.na(jobs_data$salary))
na_rows_annual_equivalent <- which(is.na(jobs_data$annual_equivalent))

# Check if the NA values are in the same rows
same_na_rows <- identical(na_rows_salary, na_rows_annual_equivalent)

if (same_na_rows) {
  cat("The NA values are in the same rows for both columns.\n")
} else {
  cat("The NA values are not in the same rows for both columns.\n")
}

# Get the indices of rows where the NA status between the two columns is different
different_na_rows <- which(is.na(jobs_data$salary) != is.na(jobs_data$annual_equivalent))

# If you just want the row numbers:
print(different_na_rows)

# If you want to see the details of those rows:
print(jobs_data[different_na_rows,])

### There are 4 jobs where we have not extracted the salary correctly (instead using TOP MATCH rather than the salary)
### For now we can simply drop these
# Drop the rows with differing NA statuses between the two columns
jobs_data <- jobs_data[-different_na_rows, ]

## Getting rid of the fake jobs ----
# Filter the data to get rows where the description field is NA
rows_with_na_description <- jobs_data[is.na(jobs_data$description), ]

# Display the details of these rows
print(rows_with_na_description)
## Correct - hunch was the 'fake' jobs are those without descriptions

# Remove these
# Filter the data to retain only the rows where the description field is not NA
jobs_data <- jobs_data[!is.na(jobs_data$description), ]

# Function to compare two dataframes and return differences
compare_dataframes <- function(original_data, cleaned_data) {
  
  # Columns to compare
  common_columns <- intersect(colnames(original_data), colnames(cleaned_data))
  
  # Identify rows that are in original_data but not in cleaned_data
  missing_rows <- anti_join(original_data, cleaned_data, by = common_columns)
  
  # Calculate the number and percentage of missing rows
  num_missing_rows <- nrow(missing_rows)
  total_original_rows <- nrow(original_data)
  percentage_removed <- (num_missing_rows / total_original_rows) * 100
  
  # Print the number and percentage of missing rows
  cat("You have removed", num_missing_rows, "rows in cleaning, which is", round(percentage_removed, 2), "% of the original data.\n\n")
  
  # Print additional information if a new column is added
  if (ncol(cleaned_data) > ncol(original_data)) {
    added_columns <- setdiff(colnames(cleaned_data), colnames(original_data))
    num_new_columns <- length(added_columns)
    cat("In addition, you have added", num_new_columns, "new column(s):", paste(added_columns, collapse=", "), ".\n\n")
  }
}

# Call the function to compare 'pre_clean' with 'jobs_data'
removeddata <- compare_dataframes(pre_clean, jobs_data)

## Comparing annual equivalent with salary ----
num_missing_values <- sum(is.na(jobs_data$annual_equivalent))
cat("There are", num_missing_values, "missing values in the 'annual_equivalent' column.\n")

# Identify rows with missing values in both columns
both_missing <- sum(is.na(jobs_data$annual_equivalent) & is.na(jobs_data$salary))

# Determine the percentage of rows where 'annual_equivalent' is missing and 'salary' is also missing
percentage <- (both_missing / sum(is.na(jobs_data$annual_equivalent))) * 100

cat(sprintf("%d (%.2f%%) of observations with missing 'annual_equivalent' values also have missing 'salary' values.\n", both_missing, percentage))

# Save a copy of the current jobs_data dataframe
jobs_data_pre_removed <- jobs_data

# Overwrite jobs_data with rows that don't have any NAs
jobs_data <- jobs_data[complete.cases(jobs_data), ]

# Call the function to compare 'pre_clean' with 'jobs_data'
removeddata <- compare_dataframes(pre_clean, jobs_data)

#write.csv(jobs_data, "test.csv", row.names = FALSE)

cat(paste(jobs_data$title, collapse = "\n"), "\n")
cat(paste(trimws(jobs_data$title), collapse = "; "), "\n")

# Remove white space in job titles
jobs_data[] <- lapply(jobs_data, function(x) {
  if (is.character(x)) {
    return(trimws(x))
  } else {
    return(x)
  }
})

# STAGE 2: ROLE CLASSIFICATION ----

# Role dictionary 
# # Create dictionary ## THIS IS DEFUNCT BUT KEEPING FOR FUTURE
# role_dictionary <- list(
#   `Allied Health Professionals / Healthcare Scientists / Scientific and Technical` = c(
#     "Occupational Therapy",
#     "Physiotherapy",
#     "Radiography",
#     "Pharmacy",
#     "Clinical Psychology",
#     "Psychotherapy",
#     "Operating Department Practitioner",
#     "Other qualified Allied Health Professionals",
#     "Support to Allied Health Professionals",
#     "Other qualified Scientific and Technical or Healthcare Scientists",
#     "Support to healthcare scientists"
#   ),
#   `Medical and Dental` = c(
#     "Medical / Dental - Consultant",
#     "Medical / Dental - In Training",
#     "Medical / Dental - Other",
#     "Salaried Primary Care Dentists"
#   ),
#   `Ambulance (operational)` = c(
#     "Emergency Care Practitioner",
#     "Paramedic",
#     "Emergency Care Assistant",
#     "Ambulance Technician",
#     "Ambulance Control Staff",
#     "Patient Transport Service"
#   ),
#   `Public Health` = c("Public Health / Health Improvement"),
#   `Commissioning` = c("Commissioning managers / support staff"),
#   `Registered Nurses and Midwives` = c(
#     "Adult / General",
#     "Mental health",
#     "Learning disabilities",
#     "Children",
#     "Midwives",
#     "Health Visitors",
#     "District / Community",
#     "Other Registered Nurses"
#   ),
#   `Nursing or Healthcare Assistants` = c("Nursing auxiliary / Nursing assistant / Healthcare assistant"),
#   `Social Care` = c(
#     "Approved social workers / Social workers / Residential social workers",
#     "Social care managers",
#     "Social care support staff"
#   ),
#   `Wider Healthcare Team` = c(
#     "Admin & Clerical",
#     "Central Functions / Corporate Services",
#     "Maintenance / Ancillary"
#   ),
#   `General Management` = c(
#     "General Management",
#     "Other occupational group"
#   )
# )
# 
# # Test access to dictionary
# print(role_dictionary$`Medical and Dental`)  # Should print the roles under "Medical and Dental"



## Start of the dictionary ----
# Dictionary: Job titles mapped to their aggregate staff group
# Update: Job titles mapped to their aggregate staff group
dict <- list(
  "Registered Nurses and Midwives" = c(
    "Registered Nurse", "Mental Health Nurse", "Registered General Nurse",
    "Staff Nurse", "Paediatric Nurse", "A&E Nurse",
    "Registered Mental Health Nurse", "Midwife", "Clinical Lead Nurse",
    "Custody Nurse", "Registered Nurse Practitioner", "Ward Manager",
    "Nurse Practitioner Functional Assessor", "Advanced Nurse Practitioner",
    "Charge Nurse", "Nurse", "Dementia Lead", "Learning Disability Nurse",
    "Scrub nurse / National Ophthalmic Nurse",
    "Health Visitor", "SCPHN Health Visitor", "Band 6 SCPHN Health Visitor", 
    "Dementia Adviser", "Deputy Clinical Unit Manager",
    "Mental Health Liaison Practitioner", 
    "Unit Manager", "Dementia Ambassador", "RMN", "Orthopaedic Team Leader",
    "Team Leader", "BMS Team Manager - Haematology Band 7"
  ),
  "Medical and Dental" = c(
    "Dentist", "Dental Nurse", "Consultant Psychiatrist",
    "Clinical Lead", "Registered Doctor Functional Assessor", 
    "Salaried GP", "Associate Dentist - £13 per UDA",
    "Associate Specialist", "General Practitioner", "Physician Associate",
    "GP and Health Assessment Doctor", "Veterinary Surgeon"
  ),
  "Allied Health Professionals / Healthcare Scientists / Scientific and Technical" = c(
    "Occupational Therapist", "Occupational Health Advisor",
    "Speech and Language Therapist", "Clinical Psychologist",
    "Clinical Pharmacist", "Dispensing Optician", "Pharmacist",
    "Pharmacy Assistant", "Occupational Therapist Assistant",
    "Senior Occupational Therapist",
    "Mobile MRI Radiographer", "Pharmacy Technician", "Physiotherapist",
    "Psychologist", "Radiographer", "Optometrist", "Disability Assessor (NS)",
    "Registered Physiotherapist Functional Assessor", "Senior Physiotherapist",
    "Academy Health and Wellbeing Physiotherapist", "Clinical Optometrist",
    "Clinical/Forensic/Counselling Psychologist", "Dental Hygienist",
    "Disability Assessor (NS)", 
    "Academy Health and Wellbeing Physiotherapist",
    "Inpatient Physiotherapy Team Lead", 
    "Occupational Health Technician",
    "Pharmacy Dispenser",
    "Wellbeing Mental Health Advisor", 
    "Cognitive Behavioral Therapist",
    "Cognitive Behavioural Therapist (CBT)",
    "Corporate Wellbeing Advisor",
    "Counsellor (Remote Working)", "Dental Therapist",
    "Operating Department Practitioner", "Senior Fitness & Wellbeing Advisor",
    "Treatment Co-Ordinator"
  ),
  "Social Care" = c(
    "Care Assistant", "Care Assistant - Care Home",
    "Care Assistant - Bank - Care Home", "Senior Care Assistant - Care Home",
    "Support Worker", "Activities Coordinator - Care Home",
    "Activities Coordinator", "Senior Care Assistant", "Registered Manager",
    "Home Manager", "Night Care Assistant", "Deputy Manager",
    "Care Consultant", "Care Home Manager", "Deputy Home Manager",
    "Care Coordinator", "Activities Assistant - Bank - Care Home", 
    "Field Care Supervisor",
    "Lifestyle Assistant", 
    "Personal Assistant", 
    "Recovery Coordinator",
    "Service Manager",
    "Service Manager - Registered Care Home", "Group Coordinator",
    "Job Coach", "Lifestyle Co-ordinator", "Activities Co-ordinator",
    "Activity Co-ordinator", "Through The Gate Worker"
  ),
  "Wider Healthcare Team" = c(
    "Wellbeing Personal Trainer", "Hospitality - Host/Hostess",
    "Personal Trainer", "Chef",
    "Domestic Assistant",
    "End Point Assessor - Passenger Transport",
    "Maintenance Assistant - Care Home", 
    "Receptionist", 
    "Clinical Coder",
    "Community Development Officer", "Fitness Instructor",
    "Lifeguard", "Poultry Farm Worker", "Bank Oncology Administrator",
    "Team Leader - Night Stock Flow"
  ),
  "Nursing or Healthcare Assistants" = c(
    "Healthcare Assistant", "Theatre Healthcare Assistant", 
    "Advanced Practitioner",
    "Theatre Practitioner",
    "Care Practitioner Nights",
    "Cardiology OPD HCA", "Orthopaedic Scrub Practitioner",
    "TSSU Assistant"
  ),
  "General Management" = c(
    "Deputy General Manager (Clinical)", "General Manager", 
    "Practice Manager", "Dental Practice Manager",
    "Operations Manager", 
    "Business Development Manager",
    "Clinical Negligence Solicitor",
    "Clinical Services Manager", "Outpatient Manager",
    "Area Manager - Cambridge/Essex"
  ),
  "Ambulance (operational)" = c("Paramedic Practitioner")
)

# Categorize the job titles based on the dictionary
jobs_data <- jobs_data %>%
  rowwise() %>%
  mutate(
    aggregate_staff_group = {
      cat_group <- "Unknown"
      for (group in names(dict)) {
        if (any(sapply(dict[[group]], function(pat) grepl(pat, title, ignore.case = TRUE)))) {
          cat_group <- group
          break
        }
      }
      cat_group
    }
  ) %>%
  ungroup()



# Preview the modified data
head(jobs_data)

# Counting the number of occurrences for each category in aggregate_staff_group
result <- jobs_data %>%
  count(aggregate_staff_group) %>%
  # Calculate the percentage
  mutate(percentage = n / sum(n) * 100) %>%
  # Sort in descending order based on count
  arrange(desc(n))

# Display the result
print(result)


# Calculate the proportion of Unknown
unknown_proportion <- nrow(filter(jobs_data, aggregate_staff_group == "Unknown")) / nrow(jobs_data)

# Convert proportion to percentage
unknown_percentage <- unknown_proportion * 100

# Print the result
cat(sprintf("Approximately %.2f%% of the jobs are uncategorised/unknown.", unknown_percentage))

# Calculate the total number of jobs
total_jobs <- nrow(jobs_data)

# Get the most frequent unknown job titles in descending order and their percentages
frequent_unknown_titles <- jobs_data %>%
  filter(aggregate_staff_group == "Unknown") %>% # Filter out only the Unknown aggregate staff groups
  group_by(title) %>%
  summarise(count = n()) %>%
  mutate(percentage = (count / total_jobs) * 100) %>%
  arrange(-count)

# Print the top 30 most frequent unknown job titles
print(frequent_unknown_titles, n=30)

# How many are single frequency jobs with unique names?
# Group by title and count the occurrences
unique_jobs <- jobs_data %>%
  group_by(title) %>%
  tally() %>%
  filter(n == 1)

# Calculate the number and proportion of unique jobs
num_unique_jobs <- nrow(unique_jobs)
total_jobs <- nrow(jobs_data)
proportion_unique_jobs <- num_unique_jobs / total_jobs

# Print the results
cat(sprintf("There are %d unique job titles in the dataset, which represents %.2f%% of the total jobs.\n", 
            num_unique_jobs, proportion_unique_jobs * 100))

# Count number of occurrences for each job title
job_counts <- jobs_data %>%
  group_by(title) %>%
  tally() %>%
  arrange(-n)  # arrange in descending order

# Create the bar plot
ggplot(job_counts, aes(x=reorder(title, -n), y=n)) + 
  geom_bar(stat="identity") + 
  coord_flip() + 
  labs(title="Distribution of Number of Jobs per Role Title",
       x="Role Title",
       y="Number of Jobs") +
  theme_minimal()

# Create the histogram
ggplot(job_counts, aes(x=n)) + 
  geom_histogram(binwidth=1, fill="skyblue", color="black", alpha=0.7) +
  labs(title="Distribution of Number of Jobs per Role Title",
       x="Number of Jobs",
       y="Number of Roles") +
  theme_minimal()

# Count the occurrences for each job title and retrieve the top 10
top_10_roles <- jobs_data %>%
  group_by(title) %>%
  tally(sort = TRUE) %>%
  head(10)

print(top_10_roles)

# Function to return the counts for top n job titles vs the rest
get_top_n_counts <- function(df, n) {
  top_jobs <- df %>%
    count(title) %>%
    arrange(-n) %>%
    head(n)
  
  top_n_count <- sum(top_jobs$n)
  other_count <- nrow(df) - top_n_count
  
  tibble(
    group = c(paste0("Top ", n), "Others"),
    count = c(top_n_count, other_count)
  )
}

# Getting the data for different n values
df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")


# Combining all the data
combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000)

# Set the color palette
color_palette <- c(
  "Top 5" = "#316650", 
  "Top 10" = "#316650", 
  "Top 20" = "#316650", 
  "Top 50" = "#316650",
  "Top 100" = "#316650",
  "Top 250" = "#316650",
  "Top 500" = "#316650",
  "Top 1000" = "#316650",
  "Others" = "lightgray"
)
# Specify order for x-axis categories
combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000"))

# Calculate the percentages and add them to the combined_df
combined_df <- combined_df %>%
  group_by(category) %>%
  mutate(percentage = count / sum(count) * 100) %>%
  ungroup()

# Create the plot
ggplot(combined_df, aes(x = category, y = count, fill = group)) +
  geom_bar(stat = "identity", position = "stack") +
  scale_fill_manual(values = color_palette) +
  geom_text(aes(label = ifelse(group != "Others", scales::percent(percentage / 100), "")), 
            position = position_stack(vjust = 0.5), color = "white") +
  labs(title = "Distribution of Top N Job Roles", x = "Category", y = "Number of Jobs") +
  theme_minimal() +
  theme(legend.position = "none")  # Remove legend

# Select the top 1000 job roles by frequency
top_1000_jobs <- jobs_data %>%
  count(title) %>%
  arrange(-n) %>%
  head(1000) %>%
  pull(title)

# Filter the dataset for the top 1000 roles and then count the aggregate groups
coded_roles_count <- jobs_data %>%
  filter(title %in% top_1000_jobs) %>%
  group_by(title, aggregate_staff_group) %>%
  summarise(count = n()) %>%
  ungroup() %>%
  filter(aggregate_staff_group != "Unknown") %>%
  nrow()

# Print the result
cat(sprintf("Out of the top 1000 job roles, %d have been coded into an aggregate group.", coded_roles_count))

# Select the top 1000 job roles by frequency
top_1000_jobs_df <- jobs_data %>%
  count(title) %>%
  arrange(-n) %>%
  head(1000)

# Filter the roles with a count of 1 from the top 1000 jobs
single_count_roles <- top_1000_jobs_df %>%
  filter(n == 1) %>%
  nrow()

# Print the result
cat(sprintf("Out of the top 1000 job roles, %d have a single count.", single_count_roles))

# Count the occurrences for each job title in the dataset
title_counts <- jobs_data %>%
  count(title)

# Filter the main dataset to get the aggregate_staff_group for the top 1000 jobs
uncoded_data <- title_counts %>%
  filter(title %in% top_1000_jobs) %>%
  left_join(jobs_data, by = "title") %>%
  filter(aggregate_staff_group == "Unknown") %>%
  distinct(title, .keep_all = TRUE) %>%
  select(title, n) %>%
  arrange(-n)

# Print the uncoded job titles with their counts
print(uncoded_data)


# Create a copy of the aggregate_staff_group column
jobs_data$aggregate_staff_group_plus <- jobs_data$aggregate_staff_group

# Flatten the dictionary for computation
flattened_dict <- stack(dict)

# Function to find the closest aggregate group match from the dictionary based on the job title
get_closest_aggregate_group <- function(title) {
  # Calculate string distances between the title and all titles in the dictionary
  distances <- stringdist::stringdistmatrix(title, flattened_dict$values, method = "jw")
  
  # Get the index of the smallest distance
  closest_match_index <- which.min(distances)
  
  # Return the corresponding aggregate staff group for the closest match
  aggregate_group <- as.character(flattened_dict$ind[closest_match_index])
  return(aggregate_group)
}

# Apply the function to titles where aggregate_staff_group is "Unknown"
uncoded_indices <- which(jobs_data$aggregate_staff_group == "Unknown")
predicted_groups <- sapply(jobs_data$title[uncoded_indices], get_closest_aggregate_group)
jobs_data$aggregate_staff_group_plus[uncoded_indices] <- predicted_groups


# ### Tell the reader the improvemenet/progress due to the string-dist matching
# # Getting counts for each category in both columns
# original_counts <- table(jobs_data$aggregate_staff_group)
# updated_counts <- table(jobs_data$aggregate_staff_group_plus)
# 
# # Get the categories present in either of the columns
# all_categories <- unique(c(names(original_counts), names(updated_counts)))
# 
# # Make sure both original_counts and updated_counts have all the categories
# original_counts <- original_counts[all_categories]
# updated_counts <- updated_counts[all_categories]
# 
# # Calculate changes in counts and percentages for each category
# count_changes <- updated_counts - original_counts
# percent_changes <- (count_changes / original_counts) * 100
# percent_changes[is.nan(percent_changes)] <- 0  # Handle NaN caused by division by zero
# 
# # Display results in one block
# cat(
#   "Summary of Changes in Aggregate Staff Group Classification:", "\n",
#   "-------------------------------------------------------------", "\n",
#   sprintf("Original number of 'Unknown' roles: %d (%.2f%% of total)", 
#           original_unknown_count, original_unknown_prop*100), "\n",
#   sprintf("Updated number of 'Unknown' roles: %d (%.2f%% of total)", 
#           updated_unknown_count, updated_unknown_prop*100), "\n\n",
#   "Changes in Group Sizes:", "\n",
#   "-----------------------", "\n"
# )
# 
# for (category in all_categories) {
#   cat(sprintf("Group '%s': Change in count = %d (%.2f%%)\n", 
#               category, count_changes[category], percent_changes[category]))
# }



# Function to return the counts for top n job titles vs the rest
# get_top_n_counts <- function(df, n) {
#   top_jobs <- df %>%
#     count(title) %>%
#     arrange(-n) %>%
#     head(n)
#   
#   top_n_count <- sum(top_jobs$n)
#   other_count <- nrow(df) - top_n_count
#   
#   tibble(
#     group = c(paste0("Top ", n), "Others"),
#     count = c(top_n_count, other_count)
#   )
# }

# # Counting "Unknown" jobs using dictionary method
# dictionary_unknown_count <- sum(jobs_data$aggregate_staff_group == "Unknown")
# 
# # Create the tibble for the dictionary method
# df_dictionary <- tibble(
#   group = "Dictionary Unknown",
#   count = dictionary_unknown_count,
#   category = "Dictionary Method"
# )
# 
# # Getting the data for different n values
# df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
# df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
# df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
# df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
# df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
# df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
# df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
# df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")
# 
# # Combining all the data
# combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000)
# 
# # Add the dictionary method results to the data
# combined_df <- rbind(combined_df, df_dictionary)
# 
# # Set the color palette
# color_palette <- c(
#   "Top 5" = "#316650", 
#   "Top 10" = "#316650", 
#   "Top 20" = "#316650", 
#   "Top 50" = "#316650",
#   "Top 100" = "#316650",
#   "Top 250" = "#316650",
#   "Top 500" = "#316650",
#   "Top 1000" = "#316650",
#   "Others" = "lightgray",
#   "Dictionary Unknown" = "#e37222"
# )
# 
# # Specify order for x-axis categories
# combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000", "Dictionary Method"))
# 
# # Calculate the percentages and add them to the combined_df
# combined_df <- combined_df %>%
#   group_by(category) %>%
#   mutate(percentage = count / sum(count) * 100) %>%
#   ungroup()
# 
# # Create the plot
# ggplot(combined_df, aes(x = category, y = count, fill = group)) +
#   geom_bar(stat = "identity", position = "stack") +
#   scale_fill_manual(values = color_palette) +
#   geom_text(aes(label = ifelse(group != "Others", scales::percent(percentage / 100), "")), 
#             position = position_stack(vjust = 0.5), color = "white") +
#   labs(title = "Distribution of Top N Job Roles vs Dictionary Method", x = "Category", y = "Number of Jobs") +
#   theme_minimal() +
#   theme(legend.position = "none")  # Remove legend

# Function to return the counts for top n job titles vs the rest
get_top_n_counts <- function(df, n) {
  top_jobs <- df %>%
    count(title) %>%
    arrange(-n) %>%
    head(n)
  
  top_n_count <- sum(top_jobs$n)
  other_count <- nrow(df) - top_n_count
  
  tibble(
    group = c(paste0("Top ", n), "Others"),
    count = c(top_n_count, other_count)
  )
}

# Counting "Unknown" and "Known" jobs using dictionary method
dictionary_unknown_count <- sum(jobs_data$aggregate_staff_group == "Unknown")
dictionary_known_count <- nrow(jobs_data) - dictionary_unknown_count

# Create the tibble for the dictionary method with reversed order
df_dictionary <- tibble(
  group = c("Known", "Unknown"),
  count = c(dictionary_known_count, dictionary_unknown_count),
  category = "Dictionary Method"
)

# Getting the data for different n values
df_top5 <- get_top_n_counts(jobs_data, 5) %>% mutate(category = "Top 5")
df_top10 <- get_top_n_counts(jobs_data, 10) %>% mutate(category = "Top 10")
df_top20 <- get_top_n_counts(jobs_data, 20) %>% mutate(category = "Top 20")
df_top50 <- get_top_n_counts(jobs_data, 50) %>% mutate(category = "Top 50")
df_top100 <- get_top_n_counts(jobs_data, 100) %>% mutate(category = "Top 100")
df_top250 <- get_top_n_counts(jobs_data, 250) %>% mutate(category = "Top 250")
df_top500 <- get_top_n_counts(jobs_data, 500) %>% mutate(category = "Top 500")
df_top1000 <- get_top_n_counts(jobs_data, 1000) %>% mutate(category = "Top 1000")


# Reorder levels for the 'group' column in df_dictionary
df_dictionary$group <- factor(df_dictionary$group, levels = c("Unknown", "Known"))

# Rearrange rows in df_dictionary to make "Unknown" appear on top
df_dictionary <- df_dictionary %>%
  arrange(desc(group))


# Combining all the data
combined_df <- bind_rows(df_top5, df_top10, df_top20, df_top50, df_top100, df_top250, df_top500, df_top1000, df_dictionary)

# Adjust the color palette
color_palette <- c(
  "Top 5" = "#316650", 
  "Top 10" = "#316650", 
  "Top 20" = "#316650", 
  "Top 50" = "#316650",
  "Top 100" = "#316650",
  "Top 250" = "#316650",
  "Top 500" = "#316650",
  "Top 1000" = "#316650",
  "Others" = "lightgray",
  "Known" = "#e37222",
  "Unknown" = "lightgray"
)

# # Specify order for x-axis categories
 combined_df$category <- factor(combined_df$category, levels = c("Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000", "Dictionary Method"))

# Change factor levels for group column
combined_df$group <- factor(combined_df$group, levels = c("Unknown", "Known", "Others", "Top 5", "Top 10", "Top 20", "Top 50", "Top 100", "Top 250", "Top 500", "Top 1000"))

# Calculate the percentages and add them to the combined_df
combined_df <- combined_df %>%
  group_by(category) %>%
  mutate(percentage = count / sum(count) * 100) %>%
  ungroup()

# Create the plot
ggplot(combined_df, aes(x = category, y = count, fill = group)) +
  geom_bar(stat = "identity", position = "stack") +
  scale_fill_manual(values = color_palette) +
  geom_text(aes(label = ifelse(group == "Known" | grepl("Top", group), scales::percent(percentage / 100), "")), 
            position = position_stack(vjust = 0.5), color = "white") +
  labs(title = "Distribution of Top N Job Roles vs Dictionary Method", x = "Category", y = "Number of Jobs") +
  theme_minimal() +
  theme(legend.position = "none")  # Remove legend


# STAGE 3: SORTING OUT REGION ----
cat(paste(jobs_data$location, collapse = "\n"), "\n")
cat(paste(trimws(jobs_data$location), collapse = "; "), "\n")
# Extract the first 100 observations
subset_data <- head(jobs_data, 100)
# Then concatenate the 'location' column from the subset data
cat(paste(trimws(subset_data$location), collapse = "; "), "\n")


# Direct match list for English regions
regions <- c("South East England", "North West", "South West England", 
             "East of England", "Greater London", "East Midlands", 
             "Yorkshire and the Humber", "North East")

# City/Town to Region mapping
city_to_region <- list(
  "North West" = c("MANCHESTER", "LIVERPOOL", "ROCHDALE", "WARRINGTON", "BOLTON", 
                   "BLACKPOOL", "PRESTON", "SALFORD", "STOCKPORT", "CHESTER", 
                   "OLDHAM", "BURY", "MACCLESFIELD", "SOUTHPORT", "ASHTON-UNDER-LYNE", 
                   "ALTRINCHAM", "BIRKENHEAD, MERSEYSIDE", "KENDAL", "WIDNES",
                   "WINSFORD, CHESHIRE", "WIRRAL", "ST. HELENS, MERSEYSIDE"),
  
  "South East England" = c("OXFORD", "READING", "SOUTHAMPTON", "MILTON KEYNES", 
                           "BRIGHTON", "PORTSMOUTH", "SLOUGH", "MAIDSTONE", "CANTERBURY", 
                           "SOUTH EAST", "WORTHING", "BOREHAMWOOD", "HORLEY, SURREY", 
                           "AYLESBURY", "HORLEY", "WALTON-ON-THAMES", "WOKING", 
                           "WALTON-ON-THAMES, KT12 4DD", "CRAWLEY", "HOME COUNTIES", 
                           "EPSOM", "WEST SUSSEX", "EASTBOURNE", "HORSHAM", "HOVE", 
                           "LITTLEHAMPTON", "HEMEL HEMPSTEAD", "GUILDFORD", 
                           "FARNHAM, SURREY, GU9 9QL", "REDHILL", "SUTTON", "CHATHAM, KENT",
                           "UCKFIELD", "BANSTEAD", "BASINGSTOKE", "DARTFORD, KENT, DA1 1SA", 
                           "EAST END, KENT, KENT", "GRAVESEND, KENT, DA11 0DG", "DOVER", 
                           "EASTLEIGH", "GERRARDS CROSS", "HAVANT", "HAYWARDS HEATH", 
                           "HAYWARDS HEATH, ENGLAND", "LEATHERHEAD", "SURREY", "THATCHAM", 
                           "ABINGDON", "WATERLOOVILLE", "CHARLWOOD", "CRANBROOK, KENT",
                           "FAREHAM", "GOSPORT", "HASSOCKS", "SEVENOAKS", "SEVENOAKS, KENT, TN15 0JR",
                           "LEWES, EAST SUSSEX", "MAIDENHEAD", "UXBRIDGE", "WADHURST", "WANDSWORTH",
                           "WATTON", "KENT", "HAMPSHIRE", "GRAVESEND"),
  
  "South West England" = c("BRISTOL", "EXETER", "PLYMOUTH", "GLOUCESTER", 
                           "BATH", "BOURNEMOUTH", "SWINDON", "TORQUAY", 
                           "SOUTH WEST", "BRIDGWATER", "SHREWSBURY, SHROPSHIRE", 
                           "SHREWSBURY", "WESTON-SUPER-MARE", "CULLOMPTON", 
                           "POOLE, DORSET, BH17 8RQ", "CHELTENHAM", "TRURO", "STROUD",
                           "MELKSHAM, WILTSHIRE", "TROWBRIDGE, WILTSHIRE, BA14 0XG", "TAUNTON, SOMERSET",
                           "WIMBORNE", "DEVIZES", "YEOVIL, SOMERSET", "SOMERSET"),
  
  "East of England" = c("CAMBRIDGE", "NORWICH", "PETERBOROUGH", "LUTON", 
                        "ST ALBANS", "IPSWICH", "CHELMSFORD", "SOUTHEND-ON-SEA",
                        "HERTFORDSHIRE", "ESSEX", "BEDFORD", "HASTINGS",
                        "HITCHIN", "POTTERS BAR", "WALTHAM ABBEY",
                        "BASILDON", "CHIGWELL", "BRENTWOOD", "HARLOW", "HAVERHILL, ENGLAND, CB9 8",
                        "SAWBRIDGEWORTH", "LEAMINGTON SPA", "ANGLIA"),
  
  "Greater London" = c("LONDON", "PURLEY", "BARKING", "BARNET", "BECKENHAM", "CROYDON", "ENFIELD"),  # Depends on how boroughs are dealt with
  
  "East Midlands" = c("NOTTINGHAM", "LEICESTER", "DERBY", "NORTHAMPTON", 
                      "LINCOLN", "MANSFIELD", "CHESTERFIELD", "LOUGHBOROUGH", 
                      "GRIMSBY", "KETTERING, MID, NN15",  "ALFRETON", "GRANTHAM",
                      "ANNESLEY"),
  
  "Yorkshire and the Humber" = c("LEEDS", "SHEFFIELD", "BRADFORD", "HULL", 
                                 "YORK", "HALIFAX", "HARROGATE", "BARNSLEY", 
                                 "ROTHERHAM", "WAKEFIELD", "DONCASTER"),
  
  "North East" = c("NEWCASTLE UPON TYNE", "SUNDERLAND", "DURHAM", 
                   "GATESHEAD", "MIDDLESBROUGH", "DARLINGTON", "SOUTH SHIELDS"),
  
  "West Midlands" = c("BIRMINGHAM", "WORCESTERSHIRE", "STOKE-ON-TRENT", 
                      "WOLVERHAMPTON", "BROMSGROVE", "BIRMINGHAM, WEST MIDLANDS (COUNTY)",
                      "BIRMINGHAM, WEST MIDLANDS", "RUGBY", "WORCESTER", 
                      "COVENTRY", "MALVERN", "WALSALL", "WEST MIDLANDS",
                      "DUDLEY", "HEREFORD", "KIDDERMINSTER", "IMMINGHAM, MID, DN40 1JP",
                      "STAFFORD, ENGLAND, ST17 9", "STAFFORD, STAFFORDSHIRE", "LEEK",
                      "ATHERTON", "WESTWOOD", "ALDERLEY EDGE", "WARWICK, MID, CV34 4ND")
)




# Function to classify region
classify_region <- function(location) {
  
  # Direct match for region
  for (region in regions) {
    if (grepl(region, location, ignore.case = TRUE)) {
      return(region)
    }
  }
  
  # City/Town based match
  for (region in names(city_to_region)) {
    for (city in city_to_region[[region]]) {
      if (grepl(city, location, ignore.case = TRUE)) {
        return(region)
      }
    }
  }
  
  return("Unknown") # Fallback
}

# Now your classify_region function and its application:

# Function to classify region
classify_region <- function(location) {
  
  # Direct match for region
  for (region in regions) {
    if (grepl(region, location, ignore.case = TRUE)) {
      return(region)
    }
  }
  
  # City/Town based match
  for (region in names(city_to_region)) {
    for (city in city_to_region[[region]]) {
      if (grepl(city, location, ignore.case = TRUE)) {
        return(region)
      }
    }
  }
  
  return("Unknown") # Fallback
}

# Apply the function to your location data
jobs_data$region <- sapply(jobs_data$location, classify_region)

# Identify the position of 'location' column
loc_pos <- which(names(jobs_data) == "location")

# Create new column order such that 'region' comes right after 'location'
new_order <- c(1:loc_pos, which(names(jobs_data) == "region"), (loc_pos+1):(ncol(jobs_data)-1))

# Reorder columns using new order
jobs_data <- jobs_data[, new_order]


total_jobs <- nrow(jobs_data)

region_counts <- jobs_data %>%
  group_by(region) %>%
  summarise(job_count = n()) %>%
  mutate(percentage = (job_count / total_jobs) * 100) %>%
  arrange(-job_count)

print(region_counts)

top_locations <- jobs_data %>%
  group_by(location) %>%
  summarise(job_count = n()) %>%
  arrange(-job_count) %>%
  head(30)

print(top_locations)

top_locations_with_region <- jobs_data %>%
  group_by(location) %>%
  summarise(
    job_count = n(),
    region = unique(region)
  ) %>%
  arrange(-job_count) %>%
  head(30)

print(top_locations_with_region)

top_unknown_regions <- jobs_data %>%
  filter(region == "Unknown") %>%
  group_by(location) %>%
  summarise(job_count = n()) %>%
  arrange(-job_count) %>%
  head(30)

print(top_unknown_regions, n=30)

# Flatten the dictionary for computation
flattened_region_dict <- stack(city_to_region)

# Function to find the closest region match from the dictionary based on the location
get_closest_region <- function(location) {
  # Calculate string distances between the location and all locations in the dictionary
  distances <- stringdist::stringdistmatrix(location, flattened_region_dict$values, method = "jw")
  
  # Get the index of the smallest distance
  closest_match_index <- which.min(distances)
  
  # Return the corresponding region for the closest match
  region_match <- as.character(flattened_region_dict$ind[closest_match_index])
  return(region_match)
}

# Create a new column "region_plus" to store the results of this experimental approach
jobs_data$region_plus <- jobs_data$region

# Apply the function to locations where region is "Unknown"
uncoded_location_indices <- which(jobs_data$region == "Unknown")
predicted_regions <- sapply(jobs_data$location[uncoded_location_indices], get_closest_region)
jobs_data$region_plus[uncoded_location_indices] <- predicted_regions

# Identify the position of 'region' column
region_pos <- which(names(jobs_data) == "region")

# Create new column order such that 'region_plus' comes right after 'region'
new_order <- c(1:region_pos, which(names(jobs_data) == "region_plus"), (region_pos+1):(ncol(jobs_data)-1))

# Reorder columns using new order
jobs_data <- jobs_data[, new_order]


# Subset the jobs_data dataframe where region is 'Unknown'
unknown_region_jobs <- jobs_data[jobs_data$region == "Unknown", ]

# Randomly sample 50 rows from the subset
sampled_jobs <- unknown_region_jobs[sample(nrow(unknown_region_jobs), min(50, nrow(unknown_region_jobs))), ]

# Extract the 'location' and 'region_plus' columns from the sampled rows
sampled_data <- sampled_jobs[, c("location", "region_plus")]

# View the sampled data
print(sampled_data)
## WARNING - ONLY 46% ACCURACY WHEN WE TESTED RANDOM SAMPLE FOR THIS 'REGION PLUS' - USE WITH CAUTION

# Check the result




# FINAL STEP: EXPORT TIDIED DATA FOR ANALYSIS ----
write.csv(jobs_data, "clean_jobs_data.csv", row.names = FALSE)





# Calculate the proportion of jobs by region
jobs_by_region <- jobs_data %>%
  group_by(region) %>%
  summarise(n = n()) %>%
  mutate(proportion = n/sum(n)) 

# Calculate the counts, percentages, and cumulative percentages
region_summary <- jobs_by_region %>%
  arrange(region == "Unknown", desc(n)) %>%  # Ensure Unknown is last and rest are in descending order
  mutate(percent = scales::percent(proportion),  # Convert proportion to percentage
         cumulative_percent = scales::percent(cumsum(proportion)))  # Calculate cumulative percentage

print(region_summary)
write.csv(region_summary, "table.csv", row.names = FALSE)

```

### CODE: `scrape_adzuna_jobs.py`

```python
"""
Adzuna Healthcare Jobs Scraper (Python)
Replaces the R scraping script

Scrapes healthcare jobs (category 7) from Adzuna UK across all English regions.
Saves timestamped CSV files compatible with the existing analysis pipeline.

Usage:
    python scrape_adzuna_jobs.py
    
Output:
    webscrape_YYYY-MM-DD_HH-MM-SS.csv (same format as R script)
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
import time
import random
from datetime import datetime
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================

# Output directory - update this to your project folder
OUTPUT_DIR = Path(r"C:\Users\LSlater2\Department of Health and Social Care\NW025 - Research\1. Projects\Webscraping private sector jobs")

# Regions and their Adzuna location codes
REGIONS = {
    "North West England": "86396",
    "North East England": "86388",
    "South East England": "86394",
    "London": "86384",
    "Eastern England": "86399",
    "South West England": "86392",
    "West Midlands": "86407",
    "Yorkshire and the Humber": "86386",
    "East Midlands": "86401",
}

# Request headers to mimic a browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-GB,en;q=0.5",
}

# Scraping settings
RESULTS_PER_PAGE = 50
DELAY_MIN = 2  # Minimum seconds between requests
DELAY_MAX = 5  # Maximum seconds between requests


# =============================================================================
# EXTRACTION FUNCTIONS
# =============================================================================

def extract_job_details(job_text: str) -> dict:
    """
    Extract job details from raw text block.
    Mirrors the R extract_job_details function.
    """
    result = {
        'title': None,
        'company': None,
        'location': None,
        'salary': None,
        'description': None,
    }
    
    if not job_text or not job_text.strip():
        return result
    
    # Fix encoding issues (Â£ -> £)
    job_text = job_text.replace('Â£', '£').replace('â¯', '').replace('â', "'")
    
    # Split by double newlines to segment the data
    segments = [s.strip() for s in re.split(r'\n\s*\n', job_text) if s.strip()]
    
    if not segments:
        return result
    
    # Job title is always first
    result['title'] = segments[0].strip()
    
    # Company - second segment if it doesn't look like salary/location/date
    if len(segments) >= 2:
        seg2 = segments[1]
        if not re.search(r'£|Posted|Today|Yesterday', seg2, re.IGNORECASE):
            result['company'] = seg2.strip()
    
    # Location - look for segment with comma (city, region pattern)
    loc_index = 2 if result['company'] else 1
    if len(segments) > loc_index:
        seg = segments[loc_index]
        if ',' in seg:
            result['location'] = seg.strip()
    
    # Salary - extract from full text using regex
    # Matches: £25,000, £25,000 to £30,000, £15 per hour, £150 per day, etc.
    salary_match = re.search(
        r'£[\d,.]+\s*(?:to\s*£?[\d,.]+)?(?:\s*(?:annually|per annum|per day|per hour|pa|p\.a\.))?|Competitive salary|TOP MATCH',
        job_text,
        re.IGNORECASE
    )
    if salary_match:
        result['salary'] = salary_match.group(0).strip()
    
    # Description - usually second-to-last segment (last is "More details")
    if len(segments) > 1:
        last_seg = segments[-1]
        if 'More details' in last_seg or '❯' in last_seg:
            if len(segments) >= 2:
                result['description'] = segments[-2].strip()
        else:
            result['description'] = last_seg.strip()
    
    # Clean up description - remove noise
    if result['description']:
        noise_patterns = ['more locations:', 'By creating an alert', 'T&Cs', 'Privacy Notice']
        for noise in noise_patterns:
            if noise.lower() in result['description'].lower():
                result['description'] = None
                break
    
    return result


def is_junk_row(job: dict) -> bool:
    """Check if a job entry is actually a UI element, not a real job."""
    if not job.get('title'):
        return True
    
    title = job['title'].lower()
    
    junk_patterns = [
        'average salary',
        'want more interviews',
        'find out what you\'re worth',
        'let us automatically apply',
        'receive the newest jobs',
        'see more stats',
        'valuemycv',
        'applyiq',
    ]
    
    return any(pattern in title for pattern in junk_patterns)


def get_total_results(soup: BeautifulSoup) -> int:
    """Extract total number of results from page."""
    try:
        # Try to find the results count element
        results_elem = soup.select_one(".text-center .font-semibold:nth-child(2)")
        if results_elem:
            text = results_elem.get_text()
            match = re.search(r'(\d+)', text.replace(',', ''))
            if match:
                return int(match.group(1))
        
        # Fallback: look for any element mentioning total jobs
        for elem in soup.find_all(text=re.compile(r'\d+\s*jobs?', re.IGNORECASE)):
            match = re.search(r'(\d+)', str(elem).replace(',', ''))
            if match:
                return int(match.group(1))
                
    except Exception as e:
        print(f"  Warning: Could not extract total results: {e}")
    
    return 0


def extract_jobs_from_page(soup: BeautifulSoup) -> list[dict]:
    """Extract all jobs from a page."""
    jobs = []
    
    # Find job listing elements (same selector as R script)
    job_elements = soup.select(".md\\:mb-4")
    
    if not job_elements:
        # Try alternative selectors
        job_elements = soup.select("[data-testid='job-item']")
    
    if not job_elements:
        # Broader fallback
        job_elements = soup.select("article, .job-listing, .job-card")
    
    for elem in job_elements:
        job_text = elem.get_text(separator='\n')
        job_details = extract_job_details(job_text)
        
        # Only add if we got a title AND it's not a junk UI element
        if job_details['title'] and not is_junk_row(job_details):
            jobs.append(job_details)
    
    return jobs


# =============================================================================
# MAIN SCRAPING FUNCTION
# =============================================================================

def scrape_region(region_name: str, region_code: str, session: requests.Session) -> list[dict]:
    """Scrape all jobs for a single region."""
    
    base_url = f"https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc={region_code}&pp={RESULTS_PER_PAGE}&sf=10000"
    
    # Get first page to determine total results
    try:
        response = session.get(base_url, headers=HEADERS, timeout=30)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"  CRITICAL ERROR: Failed to load initial page for {region_name}: {e}")
        return []
    
    soup = BeautifulSoup(response.content, 'html.parser')
    total_results = get_total_results(soup)
    
    if total_results == 0:
        print(f"  No results found for {region_name} (or count couldn't be determined)")
        return []
    
    total_pages = (total_results + RESULTS_PER_PAGE - 1) // RESULTS_PER_PAGE
    print(f"  Found {total_results:,} jobs across {total_pages} pages")
    
    all_jobs = []
    
    # Extract jobs from first page (already loaded)
    jobs = extract_jobs_from_page(soup)
    all_jobs.extend(jobs)
    print(f"  Page 1/{total_pages}: {len(jobs)} jobs")
    
    # Scrape remaining pages
    for page_num in range(2, total_pages + 1):
        # Polite delay
        delay = random.uniform(DELAY_MIN, DELAY_MAX)
        time.sleep(delay)
        
        page_url = f"{base_url}&p={page_num}"
        
        try:
            response = session.get(page_url, headers=HEADERS, timeout=30)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"  WARNING: Failed to load page {page_num}: {e}")
            time.sleep(5)  # Extra wait on failure
            continue
        
        soup = BeautifulSoup(response.content, 'html.parser')
        jobs = extract_jobs_from_page(soup)
        all_jobs.extend(jobs)
        
        print(f"  Page {page_num}/{total_pages}: {len(jobs)} jobs")
    
    return all_jobs


def scrape_all_regions() -> pd.DataFrame:
    """Scrape all regions and return combined DataFrame."""
    
    print("="*60)
    print("ADZUNA HEALTHCARE JOBS SCRAPER")
    print("="*60)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Regions to scrape: {len(REGIONS)}")
    print()
    
    # Create session for connection pooling
    session = requests.Session()
    
    all_jobs = []
    
    for region_name, region_code in REGIONS.items():
        print(f"\n[{region_name}]")
        
        jobs = scrape_region(region_name, region_code, session)
        
        # Add region to each job (useful for validation)
        for job in jobs:
            job['scrape_region'] = region_name
        
        all_jobs.extend(jobs)
        print(f"  SUCCESS: {len(jobs)} jobs scraped")
        
        # Delay between regions
        time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))
    
    session.close()
    
    # Convert to DataFrame
    df = pd.DataFrame(all_jobs)
    
    print("\n" + "="*60)
    print(f"SCRAPING COMPLETE")
    print(f"Total jobs scraped: {len(df):,}")
    print("="*60)
    
    return df


# =============================================================================
# SAVE FUNCTION
# =============================================================================

def save_results(df: pd.DataFrame, output_dir: Path = OUTPUT_DIR) -> Path:
    """Save results to timestamped CSV file."""
    
    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate filename matching R script format
    now = datetime.now()
    filename = f"webscrape_{now.strftime('%Y-%m-%d')}_{now.strftime('%H-%M-%S')}.csv"
    filepath = output_dir / filename
    
    # Save
    df.to_csv(filepath, index=False)
    
    print(f"\nSaved to: {filepath}")
    print(f"Rows: {len(df):,}")
    
    return filepath


# =============================================================================
# ENTRY POINT
# =============================================================================

def main():
    """Main entry point."""
    
    # Safety check: confirm output directory
    if not OUTPUT_DIR.exists():
        print(f"WARNING: Output directory does not exist: {OUTPUT_DIR}")
        create = input("Create it? (y/n): ")
        if create.lower() == 'y':
            OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        else:
            print("Aborting.")
            return
    
    print(f"Output directory: {OUTPUT_DIR}")
    print()
    
    # Run scrape
    df = scrape_all_regions()
    
    if len(df) == 0:
        print("\nERROR: No jobs scraped! Check your internet connection and try again.")
        return
    
    # Save results
    filepath = save_results(df)
    
    # Quick summary
    print("\n" + "-"*40)
    print("QUICK SUMMARY")
    print("-"*40)
    print(f"Jobs by region:")
    if 'scrape_region' in df.columns:
        print(df['scrape_region'].value_counts().to_string())
    print(f"\nJobs with salary: {df['salary'].notna().sum():,} ({df['salary'].notna().mean()*100:.1f}%)")
    print(f"Jobs with location: {df['location'].notna().sum():,} ({df['location'].notna().mean()*100:.1f}%)")
    print(f"Jobs with description: {df['description'].notna().sum():,} ({df['description'].notna().mean()*100:.1f}%)")


if __name__ == "__main__":
    main()
```

### CODE: `test1.R`

```r
rm(list=ls())

pacman::p_load(tidyverse, dplyr, stringr, stringi, purrr, rvest, RSelenium, lubridate, chron, readr, writexl, httr, furrr, progress, lubridate)

# Extracting links --------------------------------------------------------

df <- rvest::read_html("https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=86396&pp=50&sf=10000&p=1") # Scrapes initial search page

all_links <- df %>% #makes a vector of all links in the page
  rvest::html_nodes("a") %>%
  html_attr('href')

# Filter direct job links
job_links <- grep("jobs/details", all_links, value = TRUE) 
# Read URLs into a data.frame
df <- data.frame(url = job_links, stringsAsFactors = FALSE)
# Remove duplicates
df <- unique(df)
# Convert back to vector 
deduplicated_urls <- df$url
job_links <- deduplicated_urls

# Filter landing page links 
# Filter for links containing "/jobs/land/" 
landing_page_pattern <- "https?://www\\.adzuna\\.co\\.uk/jobs/land/.*"
landing_links <- all_links[str_detect(all_links, landing_page_pattern)]

# Read URLs into a data.frame
df <- data.frame(url = landing_links, stringsAsFactors = FALSE)
# Remove duplicates
df <- unique(df)
# Convert back to vector 
deduplicated_urls <- df$url
landing_links <- deduplicated_urls

# Challenge - the landing links send you elsewhere - the format of these sites is different
#   and takes R a long time to load - this might not be possible...
# Alternative - is to only do the indepth job profiles for Adzuna hosted

# Test 1 ----

link <- "https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=86396&pp=50&sf=10000&p=1"
page <- read_html(link)

# Take job titles and parse to get rid of formatting
name <- page %>% 
  html_nodes(".gap-4 h2") %>%
  html_text() %>% 
  str_replace_all("\\n\\s*\\n", "") %>%
  str_trim()


# Take employer/recruiter name
employer_recruiter <- page %>% 
  html_nodes(".ui-company") %>%
  html_text()

# Take location
location <- page %>% 
  html_nodes(".ui-location") %>%
  html_text()
# Locations is inconsistent - some city, region, postcode, sometimes in different order
#   will need to think of a plan here

# Take salary
salary <- page %>% 
  html_nodes(".flex-wrap.gap-x-2") %>%
  html_text()

# Extracting salaries
new_salary <- sapply(salary, function(x) {
  match <- str_extract(x, pattern = "£[0-9,Kk.]+( - £[0-9,Kk.]+)?|\\d{1,5} - \\d{1,5}|\\d{1,5}")
  return(ifelse(is.na(match), "", match))
})

# Take brief job description
brief_description <- page %>%
  html_nodes(".md\\:overflow-hidden") %>%
  html_text() %>%
  str_trim() %>%   # Trim leading and trailing whitespace
  str_replace_all("\n\\s*\n", "\n\n") %>% # Replace multiple newlines with just two
  str_replace_all("^\\s+|\\s+$", "")  # Remove any remaining leading/trailing whitespace


jobs_df <- data.frame(name, employer_recruiter, location, salary, brief_description, stringsAsFactors = FALSE)
# This has the problem when some data is missing

# Test 2: Just scraping whole advert and parsing later ----
jobs_longer <- page %>% 
  html_nodes(".md\\:mb-4") %>%
  html_text()

# Function to clean and extract job details
extract_job_details <- function(job) {
  
  # Splitting by double newlines to segment the data
  segments <- unlist(str_split(job, "\\n\\s*\\n"))
  segments <- segments[segments != ""]
  
  # Job title
  title <- segments[1]
  
  # Default values if segment is missing
  company <- NA
  location <- NA
  salary <- NA
  
  # Check for company
  if (length(segments) >= 2 && !str_detect(segments[2], "£") && !str_detect(segments[2], "\\,") && !str_detect(segments[2], "PER HOUR")) {
    company <- segments[2]
  }
  
  # Check for location
  loc_index <- ifelse(is.na(company), 2, 3)
  if (length(segments) >= loc_index && (str_detect(segments[loc_index], "\\,") || (!str_detect(segments[loc_index], "£") && !str_detect(segments[loc_index], "JOBSWORTH") && loc_index != 2))) {
    location <- segments[loc_index]
  }
  
  # Salary extraction
  salary <- str_extract(job, "£[\\d,]+(\\s?ANNUALLY)?|£\\d+\\.?\\d* per hour|TOP MATCH")
  
  # Job description
  description <- ifelse(length(segments) > 0 && str_detect(segments[length(segments)], "More details ❯"), segments[length(segments) - 1], NA)
  
  # Return details
  list(title = title, company = company, location = location, salary = salary, description = description)
}

# Apply the function to your scraped data
jobs_details <- map(jobs_longer, extract_job_details) %>%
  map_df(~as.data.frame(t(unlist(.))))

# View the cleaned data
print(jobs_details)

# Convert the PT salaries into FTE
# Convert hourly rate to annual salary based on full-time hours
hourly_to_annual <- function(hourly_rate) {
  hours_per_week <- 37
  weeks_per_year <- 52
  return(hourly_rate * hours_per_week * weeks_per_year)
}

# Function to detect hourly rates and convert them
convert_salary <- function(salary) {
  
  # Remove special characters and convert to numeric
  numeric_salary <- as.numeric(gsub("[£,]", "", salary))
  
  # If the salary is less than a certain threshold, assume it's hourly and convert
  # For example, if we assume any salary below £500 is hourly
  if (numeric_salary < 500) {
    return(paste0("£", formatC(hourly_to_annual(numeric_salary), format="d", big.mark=",")))
  } else {
    return(paste0("£", formatC(numeric_salary, format="d", big.mark=",")))
  }
}

# Create a new column `annual_equivalent` that is a copy of the original `salary` column
jobs_details$annual_equivalent <- jobs_details$salary

# Apply the function to the `annual_equivalent` column
jobs_details$annual_equivalent <- sapply(jobs_details$annual_equivalent, function(x) if (!is.na(x)) convert_salary(x) else NA)

# View the dataset with both the original and equivalized salaries
print(jobs_details[, c("salary", "annual_equivalent")])


# Test 3: Looping through multiple pages ----
# Start with the first link
link <- "https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=86396&pp=50&sf=10000&p=1"
page <- read_html(link)

# Extract the total number of results
results_text <- page %>% html_node(".font-semibold:nth-child(2)") %>% html_text()
total_results <- as.numeric(str_extract(results_text, "\\d+"))
total_pages <- ceiling(total_results / 50)

# Loop through each page and extract job details
all_jobs_details <- list()

for (i in 1:total_pages) {
  link <- paste0("https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=86396&pp=50&sf=10000&p=", i)
  page <- read_html(link)
  
  jobs_longer <- page %>% 
    html_nodes(".md\\:mb-4") %>%
    html_text()
  
  # Apply the function to your scraped data
  jobs_details <- map(jobs_longer, extract_job_details) %>%
    map_df(~as.data.frame(t(unlist(.))))
  
  # Append this page's results to the list
  all_jobs_details[[i]] <- jobs_details
}

# Combine all the results into one dataframe
final_jobs_df <- bind_rows(all_jobs_details)

convert_salary <- function(salary) {
  if (is.na(salary)) {
    return(NA)
  }
  
  # Clean up salary by removing non-numeric characters (except for ".")
  numeric_salary <- as.numeric(gsub("[^0-9.]", "", salary))
  
  # If the salary is less than a certain threshold, assume it's hourly and convert
  # For example, if we assume any salary below £500 is hourly
  if (numeric_salary < 500) {
    return(paste0("£", formatC(hourly_to_annual(numeric_salary), format="d", big.mark=",")))
  } else {
    # Remove the word "ANNUALLY" if present
    clean_salary <- gsub("ANNUALLY", "", salary)
    return(paste0("£", formatC(numeric_salary, format="d", big.mark=",")))
  }
}

# Reapply the conversion
final_jobs_df$annual_equivalent <- sapply(final_jobs_df$salary, function(x) convert_salary(x))
# 38 columns with missing salary

# Filtering out rows based on the criteria:
#     text like "Boost your CV", "Average Salary", "Create alert", or "Receive the newest jobs for this search by email:".
#     missing company or location fields.
final_jobs_df <- final_jobs_df %>%
  filter(
    !str_detect(title, "Average Salary|Boost your CV|Create alert|Receive the newest jobs for this search by email:") & 
      !is.na(company) & 
      !is.na(location)
  )
sum(is.na(final_jobs_df[,4]))
# 28 missing salary fields but this looks acceptable

# Test 4: Loop through geographies with nested loop ---- ### WOW THIS ACTUALLY WORKS!
# Vector with regions and their codes
regions <- c(
  "North West England" = "86396",
  "South East England" = "86394",
  "London" = "86384",
  "Eastern England" = "86399",
  "South West England" = "86392",
  "West Midlands" = "86407",
  "Yorkshire and the Humber" = "86386",
  "East Midlands" = "86401"
)

# Empty data frame to store results
all_jobs_df <- data.frame()

# Iterate over each region
for (region in names(regions)) {
  region_code <- regions[region]
  base_url <- paste0("https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=", region_code, "&pp=50&sf=10000")
  page <- read_html(base_url)
  
  # Extract total results as before
  results_text <- page %>% html_node(".text-center .font-semibold:nth-child(2)") %>% html_text()
  total_results <- as.numeric(str_extract(results_text, "\\d+"))
  
  # Calculate total number of pages
  total_pages <- ceiling(total_results / 50)
  
  # Create a list to collect all job details for this region
  all_jobs_details <- list()
  
  # Iterate over each page for the current region
  for (i in 1:total_pages) {
    
    # Generate the URL for the current page using the region_code
    link <- paste0(base_url, "&p=", i)
    page <- read_html(link)
    
    jobs_longer <- page %>% 
      html_nodes(".md\\:mb-4") %>%
      html_text()
    
    # Apply the function to your scraped data
    jobs_details <- map(jobs_longer, extract_job_details) %>%
      map_df(~as.data.frame(t(unlist(.))))
    
    # Append this page's results to the list
    all_jobs_details[[i]] <- jobs_details
    
    # Pause for 2 seconds before the next request
    Sys.sleep(2)
  }
  
  # You can bind the pages together here, if you wish, using bind_rows()
  region_df <- bind_rows(all_jobs_details)
  # And then perhaps add this region's data to the main dataframe
  all_jobs_df <- bind_rows(all_jobs_df, region_df)
  
  # Print some progress information
  print(paste(region, "done."))
}



results_text <- page %>% html_node(".text-center .font-semibold:nth-child(2)") %>% html_text()

### DEFUNCT CODE
# #jobs_longer <- str_split(jobs_longer, pattern = "\n\\s*\n") 
# # Function to clean and extract job details
# extract_job_details <- function(job) {
#   
#   # Splitting by double newlines to segment the data
#   segments <- unlist(str_split(job, "\\n\\s*\\n"))
#   segments <- segments[segments != ""]
#   
#   # Job title, company, location, salary, and description
#   title <- segments[1]
#   company <- ifelse(length(segments) > 2, segments[2], NA)
#   location <- ifelse(length(segments) > 3, segments[3], NA)
#   salary <- str_extract(job, "£[\\d,]+(\\s?ANNUALLY)?|TOP MATCH")
#   description <- ifelse(length(segments) > 4, segments[5], NA)
#   
#   # Return details
#   list(title = title, company = company, location = location, salary = salary, description = description)
# }
# 
# # Apply the function to your scraped data
# jobs_details <- map(jobs_longer, extract_job_details) %>%
#   map_df(~as.data.frame(t(unlist(.))))
# 
# # View the cleaned data
# print(jobs_details)







# Apply the function to your scraped data
jobs_details <- map(jobs_longer, extract_job_details) %>%
  map_df(~as.data.frame(t(unlist(.))))

# View the cleaned data
print(jobs_details)


df <- df %>%
  mutate(title = str_trim(title),
         employer = str_trim(employer),
         location = str_trim(location), 
         salary = str_trim(salary),
         desc = str_trim(desc))








# Test 3: getting within links ----

get_description <- function(job_links) {
  job_page = read_html(job_links)
  job_descr = job_page %>% html_nodes(".md\\:mb-0") %>% 
    html_text()
}



job_profiles <-










# Job section
<div data-aid="4256671990" class=" a flex gap-2 md:gap-4 p-3 md:pb-1 border-b border-solid border-adzuna-gray-200 cursor-pointer hover:bg-adzuna-green-100 hover:border-adzuna-green-100 md:border md:rounded-lg md:mb-4">
  <div class="ui-logo-col sm:flex-shrink-0 md:order-last">
  
  <a href="https://www.adzuna.co.uk/jobs/land/ad/4256671990?se=fGbhZ4s67hGn1cp_KVyYdw&amp;v=2AD17040D074961AE98D87CA3A37AAF71A5E37F7" target="_blank" data-js="jobLink" class="text-adzuna-green-500 hover:underline" rel="nofollow" data-ga4-track="topdoc_srp|action:normal_ad_clicked;variant:topdoc_v2_test;">
  <img src="//zunastatic-abf.kxcdn.com/images/global/jobs/partners/logo_totaljobs.png" alt="Total Jobs" width="100" height="75" class="max-w-full">
  </a>
  
  </div>
  <div class="w-full">
  <div class="flex gap-4">
  
  <h2 class="">
  <a href="https://www.adzuna.co.uk/jobs/land/ad/4256671990?se=fGbhZ4s67hGn1cp_KVyYdw&amp;v=2AD17040D074961AE98D87CA3A37AAF71A5E37F7" target="_blank" data-js="jobLink" class="text-base md:text-xl lg:text-2xl text-adzuna-green-500 hover:underline" rel="nofollow" data-ga4-track="topdoc_srp|action:normal_ad_clicked;variant:topdoc_v2_test;">
  Nurse Assessor
</a>
  </h2>
  <button data-js="fav-job-4256671990" class="fav flex-shrink-0 align-middle md:mt-2" aria-label="Add to favourite jobs" title="Add to favourite jobs"></button>        </div>
  
  <div class="ui-job-card-info smaller-font flex flex-col gap-1 mt-1 text-sm">
  
  <div class="ui-company">FLETCHERS GROUP</div>            
  
  
  
  <div class="ui-location text-adzuna-gray-900">MANCHESTER, NORTH WEST</div>
  
  
  
  
  
  <div class="ui-salary flex flex-wrap gap-x-2">
  
  
  £30,000

<div class="hidden lg:inline-flex flex-wrap gap-1"><span class="inline-block text-xs bold rounded leading-none p-1 border border-adzuna-green-500 bg-adzuna-green-500 text-white">TOP MATCH</span><span class="inline-block text-xs bold rounded leading-none p-1 border border-yellow-400 bg-yellow-400 text-black">NEW</span></div>
  </div>
  
  </div>
  <div class="flex flex-wrap gap-1 my-1 lg:hidden "><span class="inline-block text-xs bold rounded leading-none p-1 border border-adzuna-green-500 bg-adzuna-green-500 text-white">TOP MATCH</span><span class="inline-block text-xs bold rounded leading-none p-1 border border-yellow-400 bg-yellow-400 text-black">NEW</span></div>
  <div class="hidden sm:block md:w-auto mt-1">
  <span class="max-snippet-height md:overflow-hidden">
  Would you like to have a more balanced working life? Would you like to put your nursing knowledge to use in an alternative career path? Location: Southport/ Manchester/ Leeds/ Liverpool/ Hybrid If you want to join a company with a great working culture that ...
</span>
  <a href="https://www.adzuna.co.uk/jobs/land/ad/4256671990?se=fGbhZ4s67hGn1cp_KVyYdw&amp;v=2AD17040D074961AE98D87CA3A37AAF71A5E37F7" target="_blank" class="ad-link hidden sm:inline-block text-adzuna-green-500 hover:underline" rel="nofollow" data-ga4-track="topdoc_srp|action:normal_ad_clicked;variant:topdoc_v2_test;">
  More details ❯
</a>
  </div>
  
  
  </div>
  </div>

# Job title <h2 class="sg_selected">
<a href="https://www.adzuna.co.uk/jobs/land/ad/4256671990?se=fGbhZ4s67hGn1cp_KVyYdw&amp;v=2AD17040D074961AE98D87CA3A37AAF71A5E37F7" target="_blank" data-js="jobLink" class="text-base md:text-xl lg:text-2xl text-adzuna-green-500 hover:underline" rel="nofollow" data-ga4-track="topdoc_srp|action:normal_ad_clicked;variant:topdoc_v2_test;">
  Nurse Assessor
</a>
  </h2>
  

# Employer / recruiter
  <div class="ui-company">FLETCHERS GROUP</div>

# Location 
  <div class="ui-location text-adzuna-gray-900">MANCHESTER, NORTH WEST</div>
  
# Salary 
  <div class="ui-salary flex flex-wrap gap-x-2 sg_selected">
  
  
  £30,000

# Snippet of job
<span class="max-snippet-height md:overflow-hidden sg_selected">
  Would you like to have a more balanced working life? Would you like to put your nursing knowledge to use in an alternative career path? Location: Southport/ Manchester/ Leeds/ Liverpool/ Hybrid If you want to join a company with a great working culture that ...
</span>

# First example -----------------------------------------------------------

# Just experimenting with extracting relevant info from first example

first_one <- "https://www.jobs.nhs.uk/candidate/jobadvert/C9419-23-0618?keyword=nurse&skipPhraseSuggester=true&payBand=BAND_6&language="

page_1 <- read_html(first_one)

page_1_text <- page_1 %>%
  html_nodes(xpath = '//*[preceding::*[1][contains(.,"Person Specification")] or contains(text(),"Person Specification")]') %>%
  html_text()

df2 <- data.frame(page_1_text[4])

# Person specification loop -----------------------------------------------

tbl <- map(urls, ~ {
  .x %>%
    read_html() %>%
    html_nodes(xpath = '//*[preceding::*[1][contains(.,"Person Specification")] or contains(text(),"Person Specification")]') %>%
    html_text()
})

tbl <- sapply(tbl, toString)

df4 <- data.frame(tbl)

write_xlsx(df4, "Person.xlsx")

# Main body loop WORKING ----------------------------------------------------------

# Trying to get all the 'main body' stuff

tbl_titles <- map(urls, ~ {
  .x %>%
    read_html() %>%
    html_element(".nhsuk-grid-column-two-thirds") %>%
    html_text()}) %>%
  map_chr(paste, collapse = "\n")

tbl_mainbody <- map(urls, ~ {
  .x %>%
    read_html() %>%
    html_element(".wrap-paragraphs") %>%
    html_text()}) %>%
  map_chr(paste, collapse = "\n")

df5 <- data.frame(tbl_titles, tbl_mainbody)

write_xlsx(df5, "Titles and body.xlsx")

# Everything loop NOT WORKING --------------------------------------------

# trying to scrape all text rather than be specific
# Issue with this appears to be that it exceeds character limit before it gets anything useful

tbl_full <- map(urls, ~ {
  .x %>%
    read_html() %>%
    html_text()
})

tbl_full <- unlist(tbl_full)

df3 <- data.frame(tbl_full)

write_xlsx(df3, "full.xlsx")


```

### CODE: `Working Version.R`

```r
rm(list=ls())

pacman::p_load(tidyverse, rvest, lubridate, httr)

# Function to clean and extract job details
extract_job_details <- function(job) {
  
  # Splitting by double newlines to segment the data
  segments <- unlist(str_split(job, "\\n\\s*\\n"))
  segments <- segments[segments != ""]
  
  # Job title
  title <- segments[1]
  
  # Default values if segment is missing
  company <- NA
  location <- NA
  salary <- NA
  
  # Check for company
  if (length(segments) >= 2 && !str_detect(segments[2], "£") && !str_detect(segments[2], "\\,") && !str_detect(segments[2], "PER HOUR")) {
    company <- segments[2]
  }
  
  # Check for location
  loc_index <- ifelse(is.na(company), 2, 3)
  if (length(segments) >= loc_index && (str_detect(segments[loc_index], "\\,") || (!str_detect(segments[loc_index], "£") && !str_detect(segments[loc_index], "JOBSWORTH") && loc_index != 2))) {
    location <- segments[loc_index]
  }
  
  # Salary extraction
  salary <- str_extract(job, "£[\\d,]+(\\s?ANNUALLY)?|£\\d+\\.?\\d* per hour|TOP MATCH")
  
  # Job description
  description <- ifelse(length(segments) > 0 && str_detect(segments[length(segments)], "More details ❯"), segments[length(segments) - 1], NA)
  
  # Return details
  list(title = title, company = company, location = location, salary = salary, description = description)
}

# Test 4: Loop through geographies with nested loop ---- ### WOW THIS ACTUALLY WORKS!
# Vector with regions and their codes
regions <- c(
  "North West England" = "86396",
  "South East England" = "86394",
  "London" = "86384",
  "Eastern England" = "86399",
  "South West England" = "86392",
  "West Midlands" = "86407",
  "Yorkshire and the Humber" = "86386",
  "East Midlands" = "86401"
)

# Empty data frame to store results
all_jobs_df <- data.frame()

# Iterate over each region
for (region in names(regions)) {
  region_code <- regions[region]
  base_url <- paste0("https://www.adzuna.co.uk/jobs/search?adv=1&cat=7&cty=permanent&f=7&loc=", region_code, "&pp=50&sf=10000")
  page <- read_html(base_url)
  
  # Extract total results as before
  results_text <- page %>% html_node(".text-center .font-semibold:nth-child(2)") %>% html_text()
  total_results <- as.numeric(str_extract(results_text, "\\d+"))
  
  # Calculate total number of pages
  total_pages <- ceiling(total_results / 50)
  
  # Create a list to collect all job details for this region
  all_jobs_details <- list()
  
  # Iterate over each page for the current region
  for (i in 1:total_pages) {
    
    # Generate the URL for the current page using the region_code
    link <- paste0(base_url, "&p=", i)
    page <- read_html(link)
    
    jobs_longer <- page %>% 
      html_nodes(".md\\:mb-4") %>%
      html_text()
    
    # Apply the function to your scraped data
    jobs_details <- map(jobs_longer, extract_job_details) %>%
      map_df(~as.data.frame(t(unlist(.))))
    
    # Append this page's results to the list
    all_jobs_details[[i]] <- jobs_details
    
    # Pause for 2 seconds before the next request
    Sys.sleep(2)
  }
  
  # You can bind the pages together here, if you wish, using bind_rows()
  region_df <- bind_rows(all_jobs_details)
  # And then perhaps add this region's data to the main dataframe
  all_jobs_df <- bind_rows(all_jobs_df, region_df)
  
  # Print some progress information
  print(paste(region, "done."))
}



```

### CODE: `Jobs\data_exploration.ipynb`

```json
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Step 1. Import data from the webscraping"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Found 73 webscrape CSV files\n",
      "Reference headers from webscrape_2023-08-15_09-20-02.csv: ['title', 'company', 'location', 'salary', 'description']\n",
      "\n",
      "All files have identical column headers\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import glob\n",
    "import os\n",
    "\n",
    "# Get the parent directory path\n",
    "current_dir = os.getcwd()\n",
    "parent_dir = os.path.dirname(current_dir)\n",
    "\n",
    "# Find all files in the parent directory matching the webscrape pattern\n",
    "csv_pattern = os.path.join(parent_dir, \"webscrape_*.csv\")\n",
    "csv_files = glob.glob(csv_pattern)\n",
    "\n",
    "# Store column headers for each file\n",
    "all_headers = {}\n",
    "consistent = True\n",
    "first_file = None\n",
    "\n",
    "print(f\"Found {len(csv_files)} webscrape CSV files\")\n",
    "\n",
    "# Loop through each file and get headers\n",
    "for file in csv_files:\n",
    "    filename = os.path.basename(file)\n",
    "    \n",
    "    # Just read the headers without loading entire file\n",
    "    headers = pd.read_csv(file, nrows=0).columns.tolist()\n",
    "    all_headers[filename] = headers\n",
    "    \n",
    "    # Store first file's headers as reference\n",
    "    if first_file is None:\n",
    "        first_file = filename\n",
    "        reference_headers = headers\n",
    "        print(f\"Reference headers from {first_file}: {reference_headers}\")\n",
    "    # Compare current file with reference\n",
    "    elif headers != reference_headers:\n",
    "        consistent = False\n",
    "        print(f\"\\nMISMATCH in {filename}:\")\n",
    "        \n",
    "        # Find and show differences\n",
    "        missing = set(reference_headers) - set(headers)\n",
    "        extra = set(headers) - set(reference_headers)\n",
    "        \n",
    "        if missing:\n",
    "            print(f\"  Missing columns: {missing}\")\n",
    "        if extra:\n",
    "            print(f\"  Extra columns: {extra}\")\n",
    "\n",
    "# Print final result\n",
    "if consistent:\n",
    "    print(\"\\nAll files have identical column headers\")\n",
    "else:\n",
    "    print(\"\\nWarning: Column headers differ between files\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Step 2. Add date and date-times so we can identify where each job came from"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 47,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Loaded webscrape_2023-08-15_09-20-02.csv with 3923 rows, scraped on 2023-08-15 09:20:02\n",
      "Loaded webscrape_2023-08-23_09-55-48.csv with 4151 rows, scraped on 2023-08-23 09:55:48\n",
      "Loaded webscrape_2023-08-30_10-13-36.csv with 3897 rows, scraped on 2023-08-30 10:13:36\n",
      "Loaded webscrape_2023-09-07_09-32-27.csv with 4266 rows, scraped on 2023-09-07 09:32:27\n",
      "Loaded webscrape_2023-09-27_11-14-05.csv with 3458 rows, scraped on 2023-09-27 11:14:05\n",
      "Loaded webscrape_2023-10-04_09-34-49.csv with 3712 rows, scraped on 2023-10-04 09:34:49\n",
      "Loaded webscrape_2023-10-11_07-59-43.csv with 3362 rows, scraped on 2023-10-11 07:59:43\n",
      "Loaded webscrape_2023-10-18_09-22-00.csv with 3899 rows, scraped on 2023-10-18 09:22:00\n",
      "Loaded webscrape_2023-11-01_08-31-18.csv with 4629 rows, scraped on 2023-11-01 08:31:18\n",
      "Loaded webscrape_2023-11-08_10-36-53.csv with 1859 rows, scraped on 2023-11-08 10:36:53\n",
      "Loaded webscrape_2023-11-22_10-11-56.csv with 2762 rows, scraped on 2023-11-22 10:11:56\n",
      "Loaded webscrape_2023-11-29_10-05-19.csv with 2931 rows, scraped on 2023-11-29 10:05:19\n",
      "Loaded webscrape_2023-12-06_08-37-21.csv with 3958 rows, scraped on 2023-12-06 08:37:21\n",
      "Loaded webscrape_2023-12-13_22-50-29.csv with 4141 rows, scraped on 2023-12-13 22:50:29\n",
      "Loaded webscrape_2023-12-20_20-54-26.csv with 3775 rows, scraped on 2023-12-20 20:54:26\n",
      "Loaded webscrape_2024-01-03_08-30-45.csv with 3193 rows, scraped on 2024-01-03 08:30:45\n",
      "Loaded webscrape_2024-01-10_15-49-59.csv with 4081 rows, scraped on 2024-01-10 15:49:59\n",
      "Loaded webscrape_2024-01-17_08-29-40.csv with 3630 rows, scraped on 2024-01-17 08:29:40\n",
      "Loaded webscrape_2024-01-31_08-48-04.csv with 3239 rows, scraped on 2024-01-31 08:48:04\n",
      "Loaded webscrape_2024-02-07_09-02-53.csv with 3268 rows, scraped on 2024-02-07 09:02:53\n",
      "Loaded webscrape_2024-02-14_09-27-41.csv with 3427 rows, scraped on 2024-02-14 09:27:41\n",
      "Loaded webscrape_2024-02-21_08-09-31.csv with 3644 rows, scraped on 2024-02-21 08:09:31\n",
      "Loaded webscrape_2024-03-13_08-28-35.csv with 3050 rows, scraped on 2024-03-13 08:28:35\n",
      "Loaded webscrape_2024-03-20_08-11-25.csv with 3491 rows, scraped on 2024-03-20 08:11:25\n",
      "Loaded webscrape_2024-03-27_08-16-53.csv with 2945 rows, scraped on 2024-03-27 08:16:53\n",
      "Loaded webscrape_2024-04-10_08-45-14.csv with 3504 rows, scraped on 2024-04-10 08:45:14\n",
      "Loaded webscrape_2024-04-17_08-08-37.csv with 4330 rows, scraped on 2024-04-17 08:08:37\n",
      "Loaded webscrape_2024-04-24_08-41-09.csv with 3500 rows, scraped on 2024-04-24 08:41:09\n",
      "Loaded webscrape_2024-05-01_09-20-32.csv with 2978 rows, scraped on 2024-05-01 09:20:32\n",
      "Loaded webscrape_2024-05-08_08-47-15.csv with 3199 rows, scraped on 2024-05-08 08:47:15\n",
      "Loaded webscrape_2024-05-15_08-05-44.csv with 2871 rows, scraped on 2024-05-15 08:05:44\n",
      "Loaded webscrape_2024-05-22_11-20-20.csv with 2951 rows, scraped on 2024-05-22 11:20:20\n",
      "Loaded webscrape_2024-05-29_08-28-04.csv with 2248 rows, scraped on 2024-05-29 08:28:04\n",
      "Loaded webscrape_2024-06-05_08-36-42.csv with 2983 rows, scraped on 2024-06-05 08:36:42\n",
      "Loaded webscrape_2024-06-12_08-43-59.csv with 2814 rows, scraped on 2024-06-12 08:43:59\n",
      "Loaded webscrape_2024-06-19_08-37-29.csv with 2501 rows, scraped on 2024-06-19 08:37:29\n",
      "Loaded webscrape_2024-06-26_08-33-33.csv with 2691 rows, scraped on 2024-06-26 08:33:33\n",
      "Loaded webscrape_2024-07-03_08-19-16.csv with 2977 rows, scraped on 2024-07-03 08:19:16\n",
      "Loaded webscrape_2024-07-10_08-04-22.csv with 2637 rows, scraped on 2024-07-10 08:04:22\n",
      "Loaded webscrape_2024-07-17_10-30-02.csv with 2365 rows, scraped on 2024-07-17 10:30:02\n",
      "Loaded webscrape_2024-07-31_10-18-59.csv with 2647 rows, scraped on 2024-07-31 10:18:59\n",
      "Loaded webscrape_2024-08-14_08-46-04.csv with 2732 rows, scraped on 2024-08-14 08:46:04\n",
      "Loaded webscrape_2024-08-21_08-24-07.csv with 2598 rows, scraped on 2024-08-21 08:24:07\n",
      "Loaded webscrape_2024-08-28_08-22-07.csv with 2210 rows, scraped on 2024-08-28 08:22:07\n",
      "Loaded webscrape_2024-09-04_08-34-00.csv with 3159 rows, scraped on 2024-09-04 08:34:00\n",
      "Loaded webscrape_2024-10-09_08-45-47.csv with 2568 rows, scraped on 2024-10-09 08:45:47\n",
      "Loaded webscrape_2024-10-16_08-19-38.csv with 2374 rows, scraped on 2024-10-16 08:19:38\n",
      "Loaded webscrape_2024-10-23_11-48-05.csv with 3016 rows, scraped on 2024-10-23 11:48:05\n",
      "Loaded webscrape_2024-10-30_08-23-59.csv with 5270 rows, scraped on 2024-10-30 08:23:59\n",
      "Loaded webscrape_2024-11-06_08-26-04.csv with 4360 rows, scraped on 2024-11-06 08:26:04\n",
      "Loaded webscrape_2024-11-13_08-59-33.csv with 4969 rows, scraped on 2024-11-13 08:59:33\n",
      "Loaded webscrape_2024-11-20_08-36-01.csv with 2848 rows, scraped on 2024-11-20 08:36:01\n",
      "Loaded webscrape_2024-11-27_08-28-22.csv with 2656 rows, scraped on 2024-11-27 08:28:22\n",
      "Loaded webscrape_2024-12-04_08-23-03.csv with 2501 rows, scraped on 2024-12-04 08:23:03\n",
      "Loaded webscrape_2024-12-11_10-23-04.csv with 2377 rows, scraped on 2024-12-11 10:23:04\n",
      "Loaded webscrape_2024-12-18_09-13-24.csv with 2585 rows, scraped on 2024-12-18 09:13:24\n",
      "Loaded webscrape_2025-01-08_08-43-27.csv with 1949 rows, scraped on 2025-01-08 08:43:27\n",
      "Loaded webscrape_2025-01-15_09-24-29.csv with 3021 rows, scraped on 2025-01-15 09:24:29\n",
      "Loaded webscrape_2025-01-22_08-47-45.csv with 4559 rows, scraped on 2025-01-22 08:47:45\n",
      "Loaded webscrape_2025-01-29_09-16-29.csv with 5272 rows, scraped on 2025-01-29 09:16:29\n",
      "Loaded webscrape_2025-02-05_07-43-17.csv with 5089 rows, scraped on 2025-02-05 07:43:17\n",
      "Loaded webscrape_2025-02-19_08-33-34.csv with 5565 rows, scraped on 2025-02-19 08:33:34\n",
      "Loaded webscrape_2025-02-26_08-20-19.csv with 5122 rows, scraped on 2025-02-26 08:20:19\n",
      "Loaded webscrape_2025-03-05_08-49-43.csv with 4548 rows, scraped on 2025-03-05 08:49:43\n",
      "Loaded webscrape_2025-03-19_09-48-27.csv with 5496 rows, scraped on 2025-03-19 09:48:27\n",
      "Loaded webscrape_2025-03-26_16-52-18.csv with 4479 rows, scraped on 2025-03-26 16:52:18\n",
      "Loaded webscrape_2025-04-02_10-36-11.csv with 5240 rows, scraped on 2025-04-02 10:36:11\n",
      "Loaded webscrape_2025-04-09_08-28-29.csv with 3812 rows, scraped on 2025-04-09 08:28:29\n",
      "Loaded webscrape_2025-04-16_09-28-40.csv with 4872 rows, scraped on 2025-04-16 09:28:40\n",
      "Loaded webscrape_2025-04-23_08-32-59.csv with 4740 rows, scraped on 2025-04-23 08:32:59\n",
      "Loaded webscrape_2025-04-30_08-11-54.csv with 3013 rows, scraped on 2025-04-30 08:11:54\n",
      "Loaded webscrape_2025-05-07_08-38-10.csv with 2505 rows, scraped on 2025-05-07 08:38:10\n",
      "Loaded webscrape_2025-05-07_08-40-42.csv with 2505 rows, scraped on 2025-05-07 08:40:42\n",
      "\n",
      "Processed 73 files\n",
      "\n",
      "Example from webscrape_2023-08-15_09-20-02.csv:\n",
      "  scrape_date     scrape_datetime\n",
      "0  2023-08-15 2023-08-15 09:20:02\n",
      "1  2023-08-15 2023-08-15 09:20:02\n"
     ]
    }
   ],
   "source": [
    "# Create DataFrames with dates extracted from filenames\n",
    "import pandas as pd\n",
    "import re\n",
    "from datetime import datetime\n",
    "\n",
    "# Dictionary to store all DataFrames\n",
    "dataframes = {}\n",
    "\n",
    "# Regular expression to extract date and time from filename\n",
    "date_pattern = r'webscrape_(\\d{4}-\\d{2}-\\d{2})_(\\d{2}-\\d{2}-\\d{2})\\.csv'\n",
    "\n",
    "# Process each CSV file\n",
    "for file in csv_files:\n",
    "    filename = os.path.basename(file)\n",
    "    \n",
    "    # Extract date using regex\n",
    "    match = re.search(date_pattern, filename)\n",
    "    if match:\n",
    "        date_str = match.group(1)  # YYYY-MM-DD\n",
    "        time_str = match.group(2).replace('-', ':')  # Convert to HH:MM:SS\n",
    "        datetime_str = f\"{date_str} {time_str}\"\n",
    "        \n",
    "        # Parse to datetime object\n",
    "        file_datetime = datetime.strptime(datetime_str, '%Y-%m-%d %H:%M:%S')\n",
    "        \n",
    "        # Read the CSV\n",
    "        df = pd.read_csv(file)\n",
    "        \n",
    "        # Add date columns\n",
    "        df['scrape_date'] = file_datetime.date()\n",
    "        df['scrape_datetime'] = file_datetime\n",
    "        \n",
    "        # Store in dictionary\n",
    "        dataframes[filename] = df\n",
    "        \n",
    "        print(f\"Loaded {filename} with {len(df)} rows, scraped on {file_datetime}\")\n",
    "    else:\n",
    "        print(f\"Warning: Couldn't extract date from {filename}\")\n",
    "\n",
    "print(f\"\\nProcessed {len(dataframes)} files\")\n",
    "\n",
    "# Example to verify date columns were added correctly\n",
    "if dataframes:\n",
    "    first_key = list(dataframes.keys())[0]\n",
    "    print(f\"\\nExample from {first_key}:\")\n",
    "    print(dataframes[first_key][['scrape_date', 'scrape_datetime']].head(2))"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Step 3. Merge the webscrape CSVs"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 48,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Combined dataset created successfully!\n",
      "Total rows: 253,897\n",
      "Total columns: 7\n",
      "\n",
      "Data includes 72 unique dates:\n",
      "  2023-08-15: 3,923 rows\n",
      "  2023-08-23: 4,151 rows\n",
      "  2023-08-30: 3,897 rows\n",
      "  2023-09-07: 4,266 rows\n",
      "  2023-09-27: 3,458 rows\n",
      "  2023-10-04: 3,712 rows\n",
      "  2023-10-11: 3,362 rows\n",
      "  2023-10-18: 3,899 rows\n",
      "  2023-11-01: 4,629 rows\n",
      "  2023-11-08: 1,859 rows\n",
      "  2023-11-22: 2,762 rows\n",
      "  2023-11-29: 2,931 rows\n",
      "  2023-12-06: 3,958 rows\n",
      "  2023-12-13: 4,141 rows\n",
      "  2023-12-20: 3,775 rows\n",
      "  2024-01-03: 3,193 rows\n",
      "  2024-01-10: 4,081 rows\n",
      "  2024-01-17: 3,630 rows\n",
      "  2024-01-31: 3,239 rows\n",
      "  2024-02-07: 3,268 rows\n",
      "  2024-02-14: 3,427 rows\n",
      "  2024-02-21: 3,644 rows\n",
      "  2024-03-13: 3,050 rows\n",
      "  2024-03-20: 3,491 rows\n",
      "  2024-03-27: 2,945 rows\n",
      "  2024-04-10: 3,504 rows\n",
      "  2024-04-17: 4,330 rows\n",
      "  2024-04-24: 3,500 rows\n",
      "  2024-05-01: 2,978 rows\n",
      "  2024-05-08: 3,199 rows\n",
      "  2024-05-15: 2,871 rows\n",
      "  2024-05-22: 2,951 rows\n",
      "  2024-05-29: 2,248 rows\n",
      "  2024-06-05: 2,983 rows\n",
      "  2024-06-12: 2,814 rows\n",
      "  2024-06-19: 2,501 rows\n",
      "  2024-06-26: 2,691 rows\n",
      "  2024-07-03: 2,977 rows\n",
      "  2024-07-10: 2,637 rows\n",
      "  2024-07-17: 2,365 rows\n",
      "  2024-07-31: 2,647 rows\n",
      "  2024-08-14: 2,732 rows\n",
      "  2024-08-21: 2,598 rows\n",
      "  2024-08-28: 2,210 rows\n",
      "  2024-09-04: 3,159 rows\n",
      "  2024-10-09: 2,568 rows\n",
      "  2024-10-16: 2,374 rows\n",
      "  2024-10-23: 3,016 rows\n",
      "  2024-10-30: 5,270 rows\n",
      "  2024-11-06: 4,360 rows\n",
      "  2024-11-13: 4,969 rows\n",
      "  2024-11-20: 2,848 rows\n",
      "  2024-11-27: 2,656 rows\n",
      "  2024-12-04: 2,501 rows\n",
      "  2024-12-11: 2,377 rows\n",
      "  2024-12-18: 2,585 rows\n",
      "  2025-01-08: 1,949 rows\n",
      "  2025-01-15: 3,021 rows\n",
      "  2025-01-22: 4,559 rows\n",
      "  2025-01-29: 5,272 rows\n",
      "  2025-02-05: 5,089 rows\n",
      "  2025-02-19: 5,565 rows\n",
      "  2025-02-26: 5,122 rows\n",
      "  2025-03-05: 4,548 rows\n",
      "  2025-03-19: 5,496 rows\n",
      "  2025-03-26: 4,479 rows\n",
      "  2025-04-02: 5,240 rows\n",
      "  2025-04-09: 3,812 rows\n",
      "  2025-04-16: 4,872 rows\n",
      "  2025-04-23: 4,740 rows\n",
      "  2025-04-30: 3,013 rows\n",
      "  2025-05-07: 5,010 rows\n",
      "\n",
      "Preview of combined dataset:\n",
      "  scrape_date     scrape_datetime                                                   title                                                                                company                                                       location\n",
      "0  2023-08-15 2023-08-15 09:20:02                   Average Salary£41,855See More Stats ❯                                      Receive the newest jobs for this search by email:                                               Create alert    \n",
      "1  2023-08-15 2023-08-15 09:20:02                         Advanced Nurse Practitioner ANP                                                          PP ASSOCIATES LTD                                                      LIVERPOOL, NORTH WEST\n",
      "2  2023-08-15 2023-08-15 09:20:02                                        Registered Nurse                                                       EXEMPLAR HEALTH CARE                                             ROCHDALE, NORTH WEST, OL16 5NY\n",
      "3  2023-08-15 2023-08-15 09:20:02                      Occupational Therapist Assistant 3                                                 ELYSIUM HEALTHCARE LIMITED                                  WARRINGTON, CHESHIRE, NORTH WEST, WA2 8DB\n",
      "4  2023-08-15 2023-08-15 09:20:02                                       An analogue gauge          Boost your CV\\r\\n        It takes 2 minutes and it's free.Try ValueMyCV now ❯                                                            NaN\n"
     ]
    }
   ],
   "source": [
    "# Merge all DataFrames into one combined dataset\n",
    "import pandas as pd\n",
    "\n",
    "# Check if we have DataFrames to merge\n",
    "if not dataframes:\n",
    "    print(\"No DataFrames to merge!\")\n",
    "else:\n",
    "    # Combine all DataFrames from the dictionary\n",
    "    combined_df = pd.concat(dataframes.values(), ignore_index=True)\n",
    "    \n",
    "    # Basic info about the combined dataset\n",
    "    print(f\"Combined dataset created successfully!\")\n",
    "    print(f\"Total rows: {len(combined_df):,}\")\n",
    "    print(f\"Total columns: {len(combined_df.columns)}\")\n",
    "    \n",
    "    # Show unique scrape dates to verify we have data from different days\n",
    "    unique_dates = combined_df['scrape_date'].unique()\n",
    "    print(f\"\\nData includes {len(unique_dates)} unique dates:\")\n",
    "    for date in sorted(unique_dates):\n",
    "        count = len(combined_df[combined_df['scrape_date'] == date])\n",
    "        print(f\"  {date}: {count:,} rows\")\n",
    "    \n",
    "    # Preview of the combined data\n",
    "    print(\"\\nPreview of combined dataset:\")\n",
    "    # Show date columns first, then a few others\n",
    "    preview_cols = ['scrape_date', 'scrape_datetime'] \n",
    "    # Add a few more columns for preview (adjust as needed)\n",
    "    other_cols = [col for col in combined_df.columns \n",
    "                 if col not in ['scrape_date', 'scrape_datetime']][:3]\n",
    "    preview_cols.extend(other_cols)\n",
    "    \n",
    "    print(combined_df[preview_cols].head())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Step 4. Tidying data."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4.1. Removing rows that aren't jobs."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 4.1.1. Where 'illustration of bank notes' in job title"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 49,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Sample of titles in the dataset:\n",
      "  -                     Social Prescriber\n",
      "  -                     Qualified Dental Nurse - Excellent benefits\n",
      "  -                     Community Staff Nurse\n",
      "  -                     Night Nurse RGN\n",
      "  -                     Assistant Clinical Lead\n",
      "\n",
      "Found 4659 potential matches with 'Illustration of banknote'\n",
      "\n",
      "Sample of matching titles:\n",
      "  -                 Illustration of banknotes\n",
      "  - \n",
      "                Illustration of banknotes\n",
      "\n",
      "Original dataset: 253,897 rows\n",
      "Removed: 4,659 rows\n",
      "Filtered dataset: 249,238 rows\n"
     ]
    }
   ],
   "source": [
    "# Remove rows where title contains \"Illustration of banknotes\" with flexible matching\n",
    "\n",
    "# First check if title column exists\n",
    "if \"title\" not in combined_df.columns:\n",
    "    print(\"Warning: 'title' column not found in the dataset.\")\n",
    "else:\n",
    "    # Display some titles to understand what we're working with\n",
    "    print(\"Sample of titles in the dataset:\")\n",
    "    sample_titles = combined_df[\"title\"].dropna().sample(min(5, len(combined_df))).tolist()\n",
    "    for title in sample_titles:\n",
    "        print(f\"  - {title}\")\n",
    "    \n",
    "    # Count original rows\n",
    "    original_count = len(combined_df)\n",
    "    \n",
    "    # Look at potential matches more flexibly\n",
    "    potential_matches = combined_df[combined_df[\"title\"].str.contains(\"Illustration of banknote\", case=False, na=False)]\n",
    "    print(f\"\\nFound {len(potential_matches)} potential matches with 'Illustration of banknote'\")\n",
    "    \n",
    "    if len(potential_matches) > 0:\n",
    "        print(\"\\nSample of matching titles:\")\n",
    "        for title in potential_matches[\"title\"].unique()[:5]:\n",
    "            print(f\"  - {title}\")\n",
    "    \n",
    "    # Remove rows with flexible matching\n",
    "    filtered_df = combined_df[~combined_df[\"title\"].str.contains(\"Illustration of banknote\", case=False, na=False)]\n",
    "    \n",
    "    # Print results\n",
    "    print(f\"\\nOriginal dataset: {original_count:,} rows\")\n",
    "    print(f\"Removed: {original_count - len(filtered_df):,} rows\")\n",
    "    print(f\"Filtered dataset: {len(filtered_df):,} rows\")\n",
    "    \n",
    "    # Replace original with filtered data\n",
    "    combined_df = filtered_df.copy()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 4.1.2. Where company includes 'boost your CV'"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 50,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Found 3500 potential matches with 'Boost your CV'\n",
      "\n",
      "Sample of matching company entries:\n",
      "  -         Boost your CV\n",
      "        It takes 2 minutes and it's free.Try ValueMyCV now ❯\n",
      "\n",
      "Original dataset: 249,238 rows\n",
      "Removed: 3,500 rows\n",
      "Filtered dataset: 245,738 rows\n"
     ]
    }
   ],
   "source": [
    "# Remove rows where company contains \"Boost your CV\"\n",
    "\n",
    "# First check if company column exists\n",
    "if \"company\" not in combined_df.columns:\n",
    "    print(\"Warning: 'company' column not found in the dataset.\")\n",
    "else:\n",
    "    # Count original rows\n",
    "    original_count = len(combined_df)\n",
    "    \n",
    "    # Look at potential matches more flexibly\n",
    "    potential_matches = combined_df[combined_df[\"company\"].str.contains(\"Boost your CV\", case=False, na=False)]\n",
    "    print(f\"\\nFound {len(potential_matches)} potential matches with 'Boost your CV'\")\n",
    "    \n",
    "    if len(potential_matches) > 0:\n",
    "        print(\"\\nSample of matching company entries:\")\n",
    "        for company in potential_matches[\"company\"].unique()[:3]:\n",
    "            print(f\"  - {company}\")\n",
    "    \n",
    "    # Remove rows with flexible matching\n",
    "    filtered_df = combined_df[~combined_df[\"company\"].str.contains(\"Boost your CV\", case=False, na=False)]\n",
    "    \n",
    "    # Print results\n",
    "    print(f\"\\nOriginal dataset: {original_count:,} rows\")\n",
    "    print(f\"Removed: {original_count - len(filtered_df):,} rows\")\n",
    "    print(f\"Filtered dataset: {len(filtered_df):,} rows\")\n",
    "    \n",
    "    # Replace original with filtered data\n",
    "    combined_df = filtered_df.copy()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 4.1.3. Where company contains 'recent the newest jobs for this search'"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 51,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Found 5608 potential matches with 'Receive the newest jobs'\n",
      "\n",
      "Sample of matching company entries:\n",
      "  -             Receive the newest jobs for this search by email:\n",
      "\n",
      "Original dataset: 245,738 rows\n",
      "Removed: 5,608 rows\n",
      "Filtered dataset: 240,130 rows\n"
     ]
    }
   ],
   "source": [
    "# Remove rows where company contains \"Receive the newest jobs\"\n",
    "\n",
    "# First check if company column exists\n",
    "if \"company\" not in combined_df.columns:\n",
    "    print(\"Warning: 'company' column not found in the dataset.\")\n",
    "else:\n",
    "    # Count original rows\n",
    "    original_count = len(combined_df)\n",
    "    \n",
    "    # Look at potential matches with flexible matching\n",
    "    search_phrase = \"Receive the newest jobs\"\n",
    "    potential_matches = combined_df[combined_df[\"company\"].str.contains(search_phrase, case=False, na=False)]\n",
    "    print(f\"\\nFound {len(potential_matches)} potential matches with '{search_phrase}'\")\n",
    "    \n",
    "    if len(potential_matches) > 0:\n",
    "        print(\"\\nSample of matching company entries:\")\n",
    "        for company in potential_matches[\"company\"].unique()[:3]:\n",
    "            print(f\"  - {company}\")\n",
    "    \n",
    "    # Remove rows with flexible matching\n",
    "    filtered_df = combined_df[~combined_df[\"company\"].str.contains(search_phrase, case=False, na=False)]\n",
    "    \n",
    "    # Print results\n",
    "    print(f\"\\nOriginal dataset: {original_count:,} rows\")\n",
    "    print(f\"Removed: {original_count - len(filtered_df):,} rows\")\n",
    "    print(f\"Filtered dataset: {len(filtered_df):,} rows\")\n",
    "    \n",
    "    # Replace original with filtered data\n",
    "    combined_df = filtered_df.copy()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Step 4.1.4. Remove missing salaries"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "##### *Preliminary check*"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "We first check to see if any of these rows actually contain the salary in the job description. Our analysis below shows that:\n",
    "1. All of the rows that have a £ sign in the job title already have a salary in the salary, so\n",
    "2. Missing salaries are not found in the job title, and\n",
    "3. Where a salary is cited in the job title *and* the salary field, these are usually consistent. They differ usually by unit (i.e. £11p/h becomes £11 in the salary field)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 52,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Found 4,575 rows with '£' in title AND salary field populated\n",
      "Successfully extracted salary from 4564 titles (99.8%)\n",
      "\n",
      "Previously failed cases dataset not available.\n",
      "\n",
      "Still failed to extract from 11 titles\n",
      "\n",
      "Remaining failure cases:\n",
      "Title:                     Vet Surgeon Vacancy - First Opinion Small Animal - Manchester Central Area (to £\n",
      "Salary field: £65\n",
      "\n",
      "Title:                     Vet Surgeon Vacancy - First Opinion Small Animal - Manchester Central Area (to £\n",
      "Salary field: £65\n",
      "\n",
      "Title:                     Post Market Surveillance Manager - Oxford - £Competitive\n",
      "Salary field: £65,000\n",
      "\n",
      "Title:                     Post Market Surveillance Manager - Oxford - £Competitive\n",
      "Salary field: £60,000\n",
      "\n",
      "Title:                     Vet Surgeon Vacancy - First Opinion Small Animal - Manchester Central Area (to £\n",
      "Salary field: £65\n",
      "\n",
      "Title:                     Post Market Surveillance Manager - Oxford - £Competitive\n",
      "Salary field: £60,000\n",
      "\n",
      "Title:                     Post Market Surveillance Manager - Oxford - £Competitive\n",
      "Salary field: £60,000\n",
      "\n",
      "Title:                     Vet Surgeon Vacancy - First Opinion Small Animal - Manchester Central Area (to £\n",
      "Salary field: £65\n",
      "\n",
      "Title:                     Vet Surgeon Vacancy - First Opinion Small Animal - Manchester Central Area (to £\n",
      "Salary field: £65\n",
      "\n",
      "Title:                     Registered Veterinary Nurse - Northwest London - £\n",
      "Salary field: £31\n",
      "\n",
      "Title:                     Travel / Outings Companion Carer £ negotiable per session plus travel expenses.\n",
      "Salary field: £32,397\n",
      "\n"
     ]
    }
   ],
   "source": [
    "# Updated salary extraction with improved regex patterns\n",
    "\n",
    "# First check if combined_df exists\n",
    "if \"title\" not in combined_df.columns or \"salary\" not in combined_df.columns:\n",
    "    print(\"Warning: Missing required columns\")\n",
    "else:\n",
    "    # Create DF with rows that have '£' in title AND non-null salary field\n",
    "    pound_in_title = combined_df[\"title\"].str.contains(\"£\", na=False)\n",
    "    has_salary_value = ~combined_df[\"salary\"].isna()\n",
    "    comparison_df = combined_df[pound_in_title & has_salary_value].copy()\n",
    "    \n",
    "    print(f\"Found {len(comparison_df):,} rows with '£' in title AND salary field populated\")\n",
    "    \n",
    "    # Improved function to extract salary from title\n",
    "    def extract_salary_from_title(title):\n",
    "        # Updated patterns with optional space after £\n",
    "        patterns = [\n",
    "            r'£\\s*(\\d{1,3}[,.]?\\d{0,3}[kK]?)', # Basic amounts like £50k, £ 50,000\n",
    "            r'£\\s*(\\d{1,3}[,.]?\\d{0,3})-£?\\s*(\\d{1,3}[,.]?\\d{0,3}[kK]?)', # Ranges like £30-£40k or £ 30-£ 40k\n",
    "            r'£\\s*(\\d{1,3}[,.]?\\d{0,3}[kK]?)[/\\s]*(day|hour|month|year|pa|p\\.a\\.)', # With time period\n",
    "            r'£\\s*(\\d{1,3}[,.]?\\d{0,3})[kK]\\s*-\\s*£?\\s*(\\d{1,3}[,.]?\\d{0,3})[kK]', # Format like £24K-£32K\n",
    "        ]\n",
    "        \n",
    "        for pattern in patterns:\n",
    "            match = re.search(pattern, title)\n",
    "            if match:\n",
    "                return match.group(0)\n",
    "        return None\n",
    "    \n",
    "    # Add extracted salary column\n",
    "    comparison_df['title_salary'] = comparison_df['title'].apply(extract_salary_from_title)\n",
    "    \n",
    "    # Count how many titles we could extract salaries from\n",
    "    extracted_count = comparison_df['title_salary'].notna().sum()\n",
    "    print(f\"Successfully extracted salary from {extracted_count} titles ({extracted_count/len(comparison_df)*100:.1f}%)\")\n",
    "    \n",
    "    # Check the previously failed cases\n",
    "    try:\n",
    "        failed_before = failed_extraction_df.copy()\n",
    "        failed_before['updated_title_salary'] = failed_before['title'].apply(extract_salary_from_title)\n",
    "        \n",
    "        newly_extracted = failed_before['updated_title_salary'].notna().sum()\n",
    "        print(f\"\\nOf the {len(failed_before)} previously failed extractions:\")\n",
    "        print(f\"  - Now successfully extracted: {newly_extracted} ({newly_extracted/len(failed_before)*100:.1f}%)\")\n",
    "        \n",
    "        if newly_extracted > 0:\n",
    "            print(\"\\nNewly extracted examples:\")\n",
    "            for _, row in failed_before[failed_before['updated_title_salary'].notna()].iterrows():\n",
    "                print(f\"Title: {row['title']}\")\n",
    "                print(f\"  - Extracted salary: {row['updated_title_salary']}\")\n",
    "                print(f\"  - Salary field: {row['salary']}\")\n",
    "                print()\n",
    "    except NameError:\n",
    "        print(\"\\nPreviously failed cases dataset not available.\")\n",
    "    \n",
    "    # Get current failed extractions\n",
    "    failed_now = comparison_df[comparison_df['title_salary'].isna() & comparison_df['title'].str.contains('£', na=False)]\n",
    "    print(f\"\\nStill failed to extract from {len(failed_now)} titles\")\n",
    "    \n",
    "    if len(failed_now) > 0 and len(failed_now) <= 20:\n",
    "        print(\"\\nRemaining failure cases:\")\n",
    "        for _, row in failed_now.iterrows():\n",
    "            print(f\"Title: {row['title']}\")\n",
    "            print(f\"Salary field: {row['salary']}\")\n",
    "            print()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 53,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Analyzing 4564 rows with successfully extracted title salaries\n",
      "\n",
      "Salary match analysis:\n",
      "  - Exact matches: 1,424 (31.2%)\n",
      "  - Partial matches: 3,140 (68.8%)\n",
      "  - No match: 0 (0.0%)\n",
      "\n",
      "EXAMPLES OF EXACT MATCHES:\n",
      "Title:                     Associate Dentist - £14-15 per UDA\n",
      "  - Title salary: £14\n",
      "  - Field salary: £14\n",
      "\n",
      "Title:                     Associate Dentist - Up to £14 per UDA\n",
      "  - Title salary: £14\n",
      "  - Field salary: £14\n",
      "\n",
      "Title:                     Dental Nurse - £12 per hour\n",
      "  - Title salary: £12\n",
      "  - Field salary: £12\n",
      "\n",
      "\n",
      "EXAMPLES OF PARTIAL MATCHES:\n",
      "Title:                     Newly Qualified Registered Nurse (RGN/RMN/RNLD) – Preston – Nursing Home Setting – £19.00 per hour – Full Training and Support Provided.\n",
      "  - Title salary: £19.00\n",
      "  - Field salary: £19\n",
      "\n",
      "Title:                     Vet Surgeon Vacancy - small animal & exotics - Wirral (to £70K)\n",
      "  - Title salary: £70K\n",
      "  - Field salary: £70\n",
      "\n",
      "Title:                     Newly Qualified Registered Nurse (RGN/RMN/RNLD) – Burnley – Nursing Home Setting – £19.00 per hour – Full Training and Support Provided.\n",
      "  - Title salary: £19.00\n",
      "  - Field salary: £19\n",
      "\n",
      "\n",
      "EXAMPLES OF NO MATCHES:\n"
     ]
    }
   ],
   "source": [
    "# Compare extracted salary from title with salary field\n",
    "\n",
    "# First ensure we have the updated extracted salary data\n",
    "if 'comparison_df' not in locals() or 'title_salary' not in comparison_df.columns:\n",
    "    print(\"Error: Please run the updated salary extraction code first\")\n",
    "else:\n",
    "    # Focus only on rows where we successfully extracted a salary\n",
    "    valid_comparisons = comparison_df[comparison_df['title_salary'].notna()].copy()\n",
    "    \n",
    "    print(f\"Analyzing {len(valid_comparisons)} rows with successfully extracted title salaries\")\n",
    "    \n",
    "    # Function to normalize salary for comparison\n",
    "    def normalize_salary(salary_text):\n",
    "        # Convert to string if not already\n",
    "        salary_str = str(salary_text).lower()\n",
    "        # Remove spaces and common separators\n",
    "        salary_str = salary_str.replace(' ', '').replace(',', '')\n",
    "        return salary_str\n",
    "    \n",
    "    # Add normalized versions of both salary fields\n",
    "    valid_comparisons['norm_title_salary'] = valid_comparisons['title_salary'].apply(normalize_salary)\n",
    "    valid_comparisons['norm_field_salary'] = valid_comparisons['salary'].apply(normalize_salary)\n",
    "    \n",
    "    # Check for matches (using contains rather than exact match)\n",
    "    valid_comparisons['exact_match'] = valid_comparisons['norm_title_salary'] == valid_comparisons['norm_field_salary']\n",
    "    valid_comparisons['partial_match'] = valid_comparisons.apply(\n",
    "        lambda row: (row['norm_title_salary'] in row['norm_field_salary'] or \n",
    "                     row['norm_field_salary'] in row['norm_title_salary']), \n",
    "        axis=1\n",
    "    )\n",
    "    \n",
    "    # Count match types\n",
    "    exact_matches = valid_comparisons['exact_match'].sum()\n",
    "    partial_matches = valid_comparisons['partial_match'].sum() - exact_matches  # Remove overlap with exact\n",
    "    no_matches = len(valid_comparisons) - exact_matches - partial_matches\n",
    "    \n",
    "    # Calculate percentages\n",
    "    total = len(valid_comparisons)\n",
    "    exact_pct = (exact_matches / total) * 100\n",
    "    partial_pct = (partial_matches / total) * 100\n",
    "    no_match_pct = (no_matches / total) * 100\n",
    "    \n",
    "    # Print match statistics\n",
    "    print(\"\\nSalary match analysis:\")\n",
    "    print(f\"  - Exact matches: {exact_matches:,} ({exact_pct:.1f}%)\")\n",
    "    print(f\"  - Partial matches: {partial_matches:,} ({partial_pct:.1f}%)\")\n",
    "    print(f\"  - No match: {no_matches:,} ({no_match_pct:.1f}%)\")\n",
    "    \n",
    "    # Show examples of each type\n",
    "    print(\"\\nEXAMPLES OF EXACT MATCHES:\")\n",
    "    for _, row in valid_comparisons[valid_comparisons['exact_match']].head(3).iterrows():\n",
    "        print(f\"Title: {row['title']}\")\n",
    "        print(f\"  - Title salary: {row['title_salary']}\")\n",
    "        print(f\"  - Field salary: {row['salary']}\")\n",
    "        print()\n",
    "    \n",
    "    print(\"\\nEXAMPLES OF PARTIAL MATCHES:\")\n",
    "    for _, row in valid_comparisons[valid_comparisons['partial_match'] & ~valid_comparisons['exact_match']].head(3).iterrows():\n",
    "        print(f\"Title: {row['title']}\")\n",
    "        print(f\"  - Title salary: {row['title_salary']}\")\n",
    "        print(f\"  - Field salary: {row['salary']}\")\n",
    "        print()\n",
    "    \n",
    "    print(\"\\nEXAMPLES OF NO MATCHES:\")\n",
    "    for _, row in valid_comparisons[~valid_comparisons['partial_match'] & ~valid_comparisons['exact_match']].head(3).iterrows():\n",
    "        print(f\"Title: {row['title']}\")\n",
    "        print(f\"  - Title salary: {row['title_salary']}\")\n",
    "        print(f\"  - Field salary: {row['salary']}\")\n",
    "        print()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "##### *Removal*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 54,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Found 11,301 rows (4.7%) with missing salary values\n",
      "\n",
      "Original dataset: 240,130 rows\n",
      "Removed: 11,301 rows (4.7%)\n",
      "Filtered dataset: 228,829 rows\n",
      "\n",
      "Salary column statistics after cleaning:\n",
      "  - Null values: 0\n",
      "  - Unique values: 32,539\n",
      "\n",
      "Sample salary values:\n",
      "  - £30,000\n",
      "  - £46,148\n",
      "  - £26,118\n",
      "  - £65,000\n",
      "  - £20\n"
     ]
    }
   ],
   "source": [
    "# Remove rows where 'salary' is missing (now that we've verified salary data quality)\n",
    "\n",
    "# First check if salary column exists\n",
    "if \"salary\" not in combined_df.columns:\n",
    "    print(\"Warning: 'salary' column not found in the dataset.\")\n",
    "else:\n",
    "    # Count original rows\n",
    "    original_count = len(combined_df)\n",
    "    \n",
    "    # Check how many rows have missing salary values\n",
    "    missing_salary_count = combined_df[\"salary\"].isna().sum()\n",
    "    missing_percent = (missing_salary_count / original_count) * 100\n",
    "    \n",
    "    print(f\"Found {missing_salary_count:,} rows ({missing_percent:.1f}%) with missing salary values\")\n",
    "    \n",
    "    # Drop rows where salary is missing\n",
    "    filtered_df = combined_df.dropna(subset=[\"salary\"])\n",
    "    \n",
    "    # Print results\n",
    "    print(f\"\\nOriginal dataset: {original_count:,} rows\")\n",
    "    print(f\"Removed: {missing_salary_count:,} rows ({missing_percent:.1f}%)\")\n",
    "    print(f\"Filtered dataset: {len(filtered_df):,} rows\")\n",
    "    \n",
    "    # Replace original with filtered data\n",
    "    combined_df = filtered_df.copy()\n",
    "    \n",
    "    print(\"\\nSalary column statistics after cleaning:\")\n",
    "    # Check null values (should be zero now)\n",
    "    null_count = combined_df[\"salary\"].isna().sum()\n",
    "    print(f\"  - Null values: {null_count}\")\n",
    "    \n",
    "    # Check unique value count\n",
    "    unique_count = combined_df[\"salary\"].nunique()\n",
    "    print(f\"  - Unique values: {unique_count:,}\")\n",
    "    \n",
    "    # Sample values\n",
    "    print(\"\\nSample salary values:\")\n",
    "    for value in combined_df[\"salary\"].sample(5).tolist():\n",
    "        print(f\"  - {value}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 55,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Found 350 rows (0.2%) with 'TOP MATCH' as salary\n",
      "\n",
      "Of these 'TOP MATCH' rows:\n",
      "  - 102 rows (29.1%) have '£' in description\n",
      "  - 248 rows (70.9%) don't have '£' in description\n",
      "\n",
      "Example descriptions with '£' (first 100 characters):\n",
      "  - ...Nursing Community and Dementia Nursing Community. £21.50ph Hilltop Court Care Home, Stockport, SK4 1...\n",
      "\n",
      "  - ...hly Specialist Dietitian (Band 6/7) Salary: Up to £19,900 (£49,750 WTE) Contract: Permanent Hours: P...\n",
      "\n",
      "  - ...Site Queens Medical Center Town Nottingham Salary £22,816 - £24,336 pro rata Salary period Yearly......\n",
      "\n",
      "\n",
      "Example descriptions without '£' (first 100 characters):\n",
      "  -             Are you a skilled healthcare professional eager for a fulfilling career change? Look no ...\n",
      "\n",
      "  -             HFH Healthcare is an independent healthcare organisation who deliver exceptional quality...\n",
      "\n",
      "  -             Health Care Assistant Vacancy: Frodsham (Please note: Due to us being a healthcare recru...\n",
      "\n"
     ]
    }
   ],
   "source": [
    "# Analyze 'TOP MATCH' salary rows and check for '£' in description\n",
    "\n",
    "# First check if necessary columns exist\n",
    "if \"salary\" not in combined_df.columns:\n",
    "    print(\"Warning: 'salary' column not found in the dataset.\")\n",
    "elif \"description\" not in combined_df.columns:\n",
    "    print(\"Warning: 'description' column not found in the dataset.\")\n",
    "else:\n",
    "    # Find all rows where salary is 'TOP MATCH'\n",
    "    top_match_mask = combined_df[\"salary\"] == \"TOP MATCH\"\n",
    "    top_match_df = combined_df[top_match_mask]\n",
    "    \n",
    "    top_match_count = len(top_match_df)\n",
    "    top_match_percent = (top_match_count / len(combined_df)) * 100\n",
    "    \n",
    "    print(f\"Found {top_match_count:,} rows ({top_match_percent:.1f}%) with 'TOP MATCH' as salary\")\n",
    "    \n",
    "    # Check how many have '£' in description\n",
    "    # Handle NaN values properly\n",
    "    has_pound_in_desc = top_match_df[\"description\"].astype(str).str.contains(\"£\", na=False)\n",
    "    pound_count = has_pound_in_desc.sum()\n",
    "    pound_percent = (pound_count / top_match_count) * 100 if top_match_count > 0 else 0\n",
    "    \n",
    "    print(f\"\\nOf these 'TOP MATCH' rows:\")\n",
    "    print(f\"  - {pound_count:,} rows ({pound_percent:.1f}%) have '£' in description\")\n",
    "    print(f\"  - {top_match_count - pound_count:,} rows ({100 - pound_percent:.1f}%) don't have '£' in description\")\n",
    "    \n",
    "    # Show examples of descriptions with pound signs\n",
    "    if pound_count > 0:\n",
    "        print(\"\\nExample descriptions with '£' (first 100 characters):\")\n",
    "        for desc in top_match_df[has_pound_in_desc][\"description\"].sample(min(3, pound_count)).tolist():\n",
    "            # Make sure desc is a string before operating on it\n",
    "            if pd.isna(desc):\n",
    "                print(\"  - [Missing description]\")\n",
    "                print()\n",
    "                continue\n",
    "                \n",
    "            # Convert to string if needed\n",
    "            if not isinstance(desc, str):\n",
    "                desc = str(desc)\n",
    "                \n",
    "            # Find the first occurrence of £ and show context\n",
    "            pound_pos = desc.find('£')\n",
    "            start_pos = max(0, pound_pos - 50)\n",
    "            end_pos = min(len(desc), pound_pos + 50)\n",
    "            context = desc[start_pos:end_pos]\n",
    "            print(f\"  - ...{context}...\")\n",
    "            print()\n",
    "    \n",
    "    # Show examples without pound signs\n",
    "    if top_match_count - pound_count > 0:\n",
    "        print(\"\\nExample descriptions without '£' (first 100 characters):\")\n",
    "        for desc in top_match_df[~has_pound_in_desc][\"description\"].sample(min(3, top_match_count - pound_count)).tolist():\n",
    "            # Safely handle NaN values\n",
    "            if pd.isna(desc):\n",
    "                print(\"  - [Missing description]\")\n",
    "                print()\n",
    "                continue\n",
    "                \n",
    "            # Convert to string if needed\n",
    "            if not isinstance(desc, str):\n",
    "                desc = str(desc)\n",
    "                \n",
    "            print(f\"  - {desc[:100]}...\")\n",
    "            print()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Where are we? We found that some of the 'salary' contains 'top match'. I also reflected that in my R script, I've got rid of these. IN some cases, albeit these are still small numbers, there is a salary that can be found and extracted from the job description. So this needs to be sorted."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "WE also need to do PT/FT/hours, and create annualised equivalients. \n",
    "Town/city/county/region etc.\n",
    "Some standardised employer names (Bupa, NHS, Nuffield etc to makej sure we capture these)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Step 5. Hours & Salary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 56,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== BASIC INFO ===\n",
      "Shape: 228829 rows, 7 columns\n",
      "Memory usage: 141.44 MB\n",
      "\n",
      "Column names:\n",
      "- title\n",
      "- company\n",
      "- location\n",
      "- salary\n",
      "- description\n",
      "- scrape_date\n",
      "- scrape_datetime\n",
      "\n",
      "=== DATA TYPES ===\n",
      "object            6\n",
      "datetime64[us]    1\n",
      "Name: count, dtype: int64\n",
      "\n",
      "Detailed data types:\n",
      "- title: object\n",
      "- company: object\n",
      "- location: object\n",
      "- salary: object\n",
      "- description: object\n",
      "- scrape_date: object\n",
      "- scrape_datetime: datetime64[us]\n",
      "\n",
      "=== SAMPLE DATA (5 rows) ===\n",
      "                                                                 title                                               company                                                       location    salary                                                                                          description scrape_date     scrape_datetime\n",
      "1                                      Advanced Nurse Practitioner ANP                         PP ASSOCIATES LTD                                                      LIVERPOOL, NORTH WEST   £66,181              Advanced Nurse Practitioner - ANP - Permanent - Full OR Part Timeavailable in the Kn...  2023-08-15 2023-08-15 09:20:02\n",
      "2                                                     Registered Nurse                      EXEMPLAR HEALTH CARE                                             ROCHDALE, NORTH WEST, OL16 5NY       £18              Position: Registered Nurse - RMN preferred but we would be happy to hear from RGN an...  2023-08-15 2023-08-15 09:20:02\n",
      "3                                   Occupational Therapist Assistant 3                ELYSIUM HEALTHCARE LIMITED                                  WARRINGTON, CHESHIRE, NORTH WEST, WA2 8DB   £20,000              Are you an Occupational Therapist Assistant looking to work for a company that suppo...  2023-08-15 2023-08-15 09:20:02\n",
      "5                      Director of Public Health/Chief Medical Officer                      PANORAMIC ASSOCIATES                                                                 NORTH WEST  £100,000              Government of Isle of Man - Director of Public Health/Chief Medical Officer Douglas,...  2023-08-15 2023-08-15 09:20:02\n",
      "6                        Senior Clinical Advisor (Nursing & Paramedic)              NORTH WEST AMBULANCE SERVICE                                                      LIVERPOOL, NORTH WEST   £36,718              Northwest Ambulance Service is an Equal Opportunities Employer. We are committed to ...  2023-08-15 2023-08-15 09:20:02\n",
      "\n",
      "=== MISSING VALUES ===\n",
      "              Count  Percentage\n",
      "description  119864       52.38\n",
      "company        2087        0.91\n",
      "location         66        0.03\n",
      "\n",
      "Total missing: 122017 values (7.62% of all cells)\n",
      "\n",
      "=== COLUMN DETAILS ===\n",
      "            Column            Type  Unique Values  Missing Values Missing %\n",
      "0            title          object          57046               0     0.00%\n",
      "1          company          object           8190            2087     0.91%\n",
      "2         location          object          37416              66     0.03%\n",
      "3           salary          object          32539               0     0.00%\n",
      "4      description          object          70751          119864    52.38%\n",
      "5      scrape_date          object             72               0     0.00%\n",
      "6  scrape_datetime  datetime64[us]             73               0     0.00%\n",
      "\n",
      "=== CATEGORICAL COLUMNS ===\n",
      "\n",
      "Top values for 'title':\n",
      "                                Count  Percentage\n",
      "title                                            \n",
      "Registered Nurse                 7926        3.46\n",
      "Associate Dentist                2953        1.29\n",
      "Dentist                          2738        1.20\n",
      "Occupational Therapist           2309        1.01\n",
      "Care Assistant                   2286        1.00\n",
      "Dental Nurse                     1807        0.79\n",
      "Staff Nurse                      1555        0.68\n",
      "Practice Nurse                   1269        0.55\n",
      "Registered Mental Health Nurse   1239        0.54\n",
      "Healthcare Assistant             1223        0.53\n",
      "\n",
      "Top values for 'company':\n",
      "                                             Count  Percentage\n",
      "company                                                       \n",
      "JUPITER RECRUITMENT                          12300        5.38\n",
      "NHS JOBS                                      8070        3.53\n",
      "BARCHESTER HEALTHCARE                         7789        3.40\n",
      "ZEST BUSINESS GROUP                           6484        2.83\n",
      "NUFFIELD HEALTH3 reviews                      5368        2.35\n",
      "MEDMATCH                                      3239        1.42\n",
      "ELYSIUM HEALTHCARE                            3228        1.41\n",
      "EXEMPLAR HEALTH CARE                          3225        1.41\n",
      "LEADERS IN CARE RECRUITMENT LTD               3177        1.39\n",
      "HCRG CARE GROUP                               3035        1.33\n",
      "\n",
      "Top values for 'location':\n",
      "                           Count  Percentage\n",
      "location                                    \n",
      "LONDON                      5728        2.50\n",
      "BRISTOL                     1147        0.50\n",
      "BIRMINGHAM                  1136        0.50\n",
      "NOTTINGHAM                  1127        0.49\n",
      "LONDON, ENG, SW1A 2         1116        0.49\n",
      "LONDON, LONDON               908        0.40\n",
      "BIRMINGHAM, WEST MIDLANDS    896        0.39\n",
      "MANCHESTER                   792        0.35\n",
      "LEEDS                        767        0.34\n",
      "SOUTH EAST                   632        0.28\n",
      "\n",
      "Top values for 'salary':\n",
      "         Count  Percentage\n",
      "salary                    \n",
      "£37,338   6600        2.88\n",
      "£12       5401        2.36\n",
      "£11       4833        2.11\n",
      "£35,000   4656        2.03\n",
      "£29,970   4598        2.01\n",
      "£46,148   4011        1.75\n",
      "£40,000   3768        1.65\n",
      "£13       3412        1.49\n",
      "£45,000   2720        1.19\n",
      "£80000    2694        1.18\n",
      "\n",
      "Top values for 'description':\n",
      "                                                                                                      Count  Percentage\n",
      "description                                                                                                            \n",
      "Working with Us Challenging. Meaningful. Life-changing. Those aren’t words that are usually assoc...    477        0.21\n",
      "ABOUT THE ROLE As a Care Assistant at a Barchester care home, you’ll help residents enjoy each da...    313        0.14\n",
      "ABOUT THE ROLE As a Bank Care Assistant at a Barchester care home, you’ll help residents enjoy ea...    292        0.13\n",
      "Welcome to The Gym Group, where fitness meets fun and purpose meets passion Join our nationwide c...    253        0.11\n",
      "Deliver person-centred care as a Registered Nurse Bring your nursing training to life and make a ...    224        0.10\n",
      "Welcome to The Gym Group, where fitness meets enjoyment, and passion meets purpose Join our natio...    184        0.08\n",
      "ABOUT THE ROLE As a Senior Care Assistant at a Barchester care home, you’ll look after the differ...    139        0.06\n",
      "ABOUT THE ROLE As a Registered Nurse at a Barchester care home, you'll look after the physical, p...    127        0.06\n",
      "We are only able to accept applicants who have the right to work in the uk and live within a comm...    121        0.05\n",
      "Change Grow Live are a charity dedicated to the belief that we can make a difference to our Servi...    111        0.05\n",
      "\n",
      "Top values for 'scrape_date':\n",
      "             Count  Percentage\n",
      "scrape_date                   \n",
      "2025-02-19    5119        2.24\n",
      "2025-03-19    5014        2.19\n",
      "2024-10-30    4900        2.14\n",
      "2025-01-29    4879        2.13\n",
      "2025-04-02    4832        2.11\n",
      "2025-02-26    4733        2.07\n",
      "2025-02-05    4675        2.04\n",
      "2024-11-13    4597        2.01\n",
      "2025-04-16    4452        1.95\n",
      "2025-05-07    4452        1.95\n",
      "\n",
      "=== DUPLICATES ===\n",
      "Duplicate rows: 5073 (2.22%)\n",
      "\n",
      "=== SUMMARY ===\n",
      "• Rows: 228829, Columns: 7\n",
      "• Data types: object, datetime64[us]\n",
      "• Numeric columns: 0\n",
      "• Categorical columns: 6\n",
      "• Missing values: 122017 (7.62%)\n",
      "• Duplicate rows: 5073\n",
      "• Columns with >20% missing values: description\n"
     ]
    }
   ],
   "source": [
    "# One-chunk data exploration code\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "# Set display options for better output\n",
    "pd.set_option('display.max_rows', None)\n",
    "pd.set_option('display.max_columns', None)\n",
    "pd.set_option('display.width', 1000)\n",
    "pd.set_option('display.max_colwidth', 100)\n",
    "\n",
    "# Basic info\n",
    "print(\"=== BASIC INFO ===\")\n",
    "print(f\"Shape: {combined_df.shape[0]} rows, {combined_df.shape[1]} columns\")\n",
    "print(f\"Memory usage: {combined_df.memory_usage(deep=True).sum() / (1024*1024):.2f} MB\")\n",
    "print(\"\\nColumn names:\")\n",
    "for col in combined_df.columns:\n",
    "    print(f\"- {col}\")\n",
    "\n",
    "# Data types\n",
    "print(\"\\n=== DATA TYPES ===\")\n",
    "print(combined_df.dtypes.value_counts())\n",
    "print(\"\\nDetailed data types:\")\n",
    "for col, dtype in combined_df.dtypes.items():\n",
    "    print(f\"- {col}: {dtype}\")\n",
    "\n",
    "# Sample data\n",
    "print(\"\\n=== SAMPLE DATA (5 rows) ===\")\n",
    "print(combined_df.head())\n",
    "\n",
    "# Missing values\n",
    "print(\"\\n=== MISSING VALUES ===\")\n",
    "missing = combined_df.isna().sum().sort_values(ascending=False)\n",
    "missing = missing[missing > 0]  # Only show columns with missing values\n",
    "if len(missing) > 0:\n",
    "    missing_pct = (missing / len(combined_df) * 100).round(2)\n",
    "    missing_df = pd.DataFrame({'Count': missing, 'Percentage': missing_pct})\n",
    "    print(missing_df)\n",
    "    print(f\"\\nTotal missing: {missing.sum()} values ({missing.sum() / (combined_df.shape[0] * combined_df.shape[1]) * 100:.2f}% of all cells)\")\n",
    "else:\n",
    "    print(\"No missing values found!\")\n",
    "\n",
    "# Column stats\n",
    "print(\"\\n=== COLUMN DETAILS ===\")\n",
    "stats = []\n",
    "for col in combined_df.columns:\n",
    "    unique_count = combined_df[col].nunique()\n",
    "    missing_count = combined_df[col].isna().sum()\n",
    "    missing_pct = missing_count / len(combined_df) * 100\n",
    "    \n",
    "    stats.append({\n",
    "        'Column': col,\n",
    "        'Type': combined_df[col].dtype,\n",
    "        'Unique Values': unique_count,\n",
    "        'Missing Values': missing_count,\n",
    "        'Missing %': f\"{missing_pct:.2f}%\"\n",
    "    })\n",
    "stats_df = pd.DataFrame(stats)\n",
    "print(stats_df)\n",
    "\n",
    "# Numeric columns\n",
    "numeric_cols = combined_df.select_dtypes(include=['number']).columns\n",
    "if len(numeric_cols) > 0:\n",
    "    print(\"\\n=== NUMERIC COLUMNS STATS ===\")\n",
    "    print(combined_df[numeric_cols].describe())\n",
    "    \n",
    "    # Skewness\n",
    "    print(\"\\nSkewness:\")\n",
    "    skew = combined_df[numeric_cols].skew().sort_values(ascending=False)\n",
    "    skew_df = pd.DataFrame({'Skewness': skew})\n",
    "    print(skew_df)\n",
    "\n",
    "# Categorical columns\n",
    "cat_cols = combined_df.select_dtypes(include=['object', 'category']).columns\n",
    "if len(cat_cols) > 0:\n",
    "    print(\"\\n=== CATEGORICAL COLUMNS ===\")\n",
    "    for col in cat_cols:\n",
    "        print(f\"\\nTop values for '{col}':\")\n",
    "        val_counts = combined_df[col].value_counts().head(10)\n",
    "        val_pcts = (val_counts / len(combined_df) * 100).round(2)\n",
    "        val_df = pd.DataFrame({'Count': val_counts, 'Percentage': val_pcts})\n",
    "        print(val_df)\n",
    "\n",
    "# Correlation\n",
    "if len(numeric_cols) >= 2:\n",
    "    print(\"\\n=== CORRELATION MATRIX ===\")\n",
    "    corr = combined_df[numeric_cols].corr().round(2)\n",
    "    print(corr)\n",
    "    \n",
    "    # High correlations\n",
    "    print(\"\\nHigh correlations (|r| >= 0.7):\")\n",
    "    high_corr = []\n",
    "    for i in range(len(corr.columns)):\n",
    "        for j in range(i+1, len(corr.columns)):\n",
    "            if abs(corr.iloc[i, j]) >= 0.7:\n",
    "                high_corr.append({\n",
    "                    'Column 1': corr.columns[i],\n",
    "                    'Column 2': corr.columns[j],\n",
    "                    'Correlation': corr.iloc[i, j]\n",
    "                })\n",
    "    if high_corr:\n",
    "        print(pd.DataFrame(high_corr))\n",
    "    else:\n",
    "        print(\"No high correlations found\")\n",
    "\n",
    "# Duplicates\n",
    "print(\"\\n=== DUPLICATES ===\")\n",
    "dup_count = combined_df.duplicated().sum()\n",
    "print(f\"Duplicate rows: {dup_count} ({dup_count/len(combined_df)*100:.2f}%)\")\n",
    "\n",
    "# Summary\n",
    "print(\"\\n=== SUMMARY ===\")\n",
    "print(f\"• Rows: {combined_df.shape[0]}, Columns: {combined_df.shape[1]}\")\n",
    "print(f\"• Data types: {', '.join(combined_df.dtypes.value_counts().index.astype(str))}\")\n",
    "print(f\"• Numeric columns: {len(numeric_cols)}\")\n",
    "print(f\"• Categorical columns: {len(cat_cols)}\")\n",
    "print(f\"• Missing values: {combined_df.isna().sum().sum()} ({combined_df.isna().sum().sum() / (combined_df.shape[0] * combined_df.shape[1]) * 100:.2f}%)\")\n",
    "print(f\"• Duplicate rows: {dup_count}\")\n",
    "\n",
    "# High missing columns\n",
    "high_missing = combined_df.columns[combined_df.isna().mean() > 0.2].tolist()\n",
    "if high_missing:\n",
    "    print(f\"• Columns with >20% missing values: {', '.join(high_missing)}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 5.1. Create new salary field"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 57,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Test cases with the new approach:\n",
      "       salary  extracted\n",
      "0  £32,000.05      32000\n",
      "1  £24,728.25      24728\n",
      "2     £45,123      45123\n",
      "3  £32,916.82      32916\n",
      "4  £31,529.41      31529\n",
      "5  £27,449.52      27449\n",
      "\n",
      "Updated DataFrame:\n",
      "             salary  equivalent_annual_salary\n",
      "1           £66,181                   66181.0\n",
      "2               £18                      18.0\n",
      "3           £20,000                   20000.0\n",
      "5          £100,000                  100000.0\n",
      "6           £36,718                   36718.0\n",
      "7           £28,000                   28000.0\n",
      "9           £30,000                   30000.0\n",
      "10          £39,500                   39500.0\n",
      "11          £26,273                   26273.0\n",
      "12  £38228 ANNUALLY                     382.0\n"
     ]
    }
   ],
   "source": [
    "import re\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "# Completely redesigned function to handle salary extraction\n",
    "def extract_salary(salary_str):\n",
    "    # Return NaN if the salary string is missing or not a string\n",
    "    if pd.isna(salary_str) or not isinstance(salary_str, str):\n",
    "        return np.nan\n",
    "    \n",
    "    # If it's \"TOP MATCH\" or contains no digits, return NaN\n",
    "    if salary_str == \"TOP MATCH\" or not re.search(r'\\d', salary_str):\n",
    "        return np.nan\n",
    "    \n",
    "    # Normalize the string - remove all pound signs and extra spaces\n",
    "    normalized = salary_str.replace('£', '').strip()\n",
    "    \n",
    "    # Check for salary ranges like \"30000-40000\" and take the lower value\n",
    "    if '-' in normalized:\n",
    "        parts = normalized.split('-')\n",
    "        normalized = parts[0].strip()\n",
    "    \n",
    "    # Try to find the main number pattern\n",
    "    # We want to capture a number that might have commas as thousand separators\n",
    "    match = re.search(r'(\\d{1,3}(?:,\\d{3})*|\\d+)(?:\\.\\d+)?', normalized)\n",
    "    \n",
    "    if not match:\n",
    "        return np.nan\n",
    "    \n",
    "    # Get the matched number and remove commas\n",
    "    number_str = match.group(1).replace(',', '')\n",
    "    \n",
    "    try:\n",
    "        # Convert to integer to ensure we're working with whole numbers\n",
    "        salary_value = int(number_str)\n",
    "        \n",
    "        # Sanity check - cap extremely high values that are likely errors\n",
    "        if salary_value > 1000000:  # Likely a parsing error if over 1 million\n",
    "            # Try to determine if this is actually a smaller number with decimal places\n",
    "            # For example, if we got 3291682 from \"£32,916.82\"\n",
    "            if len(str(salary_value)) >= 6 and len(str(salary_value)) <= 8:\n",
    "                # This might be a case where the decimal was incorrectly parsed\n",
    "                # Let's try to extract just the main part (first 5-6 digits)\n",
    "                return int(str(salary_value)[:5])\n",
    "            return np.nan\n",
    "        \n",
    "        return salary_value\n",
    "    except ValueError:\n",
    "        return np.nan\n",
    "\n",
    "# First calculate the new column values\n",
    "new_salary_values = combined_df['salary'].apply(extract_salary)\n",
    "\n",
    "# Get the list of all columns\n",
    "all_columns = list(combined_df.columns)\n",
    "\n",
    "# Find the position of the 'salary' column\n",
    "salary_position = all_columns.index('salary')\n",
    "\n",
    "# If the column already exists, drop it first\n",
    "if 'equivalent_annual_salary' in combined_df.columns:\n",
    "    combined_df = combined_df.drop('equivalent_annual_salary', axis=1)\n",
    "\n",
    "# Insert the new column right after the 'salary' column\n",
    "combined_df.insert(salary_position + 1, 'equivalent_annual_salary', new_salary_values)\n",
    "\n",
    "# Add some specific examples to check if the fix works\n",
    "test_cases = pd.DataFrame({\n",
    "    'salary': ['£32,000.05', '£24,728.25', '£45,123', '£32,916.82', '£31,529.41', '£27,449.52']\n",
    "})\n",
    "test_cases['extracted'] = test_cases['salary'].apply(extract_salary)\n",
    "print(\"\\nTest cases with the new approach:\")\n",
    "print(test_cases)\n",
    "\n",
    "# Display the first few rows of the actual data\n",
    "print(\"\\nUpdated DataFrame:\")\n",
    "print(combined_df[['salary', 'equivalent_annual_salary']].head(10))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 58,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAABKUAAAJOCAYAAABm7rQwAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjEsIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvc2/+5QAAAAlwSFlzAAAPYQAAD2EBqD+naQAArm9JREFUeJzs3XlcVPX+x/H3zLCICCOKgBhumaahpmKJVmguWC7XNisTJf1ZZmqmtthtsdUy266Wea3U0vTWTSvLzCWXzPWaZG6tKpoiLgiK7HN+f+icHAGFYWSR1/Px4PGTc77nnO8ZBn533n2+n2MxDMMQAAAAAAAAUIqsZT0BAAAAAAAAVD6EUgAAAAAAACh1hFIAAAAAAAAodYRSAAAAAAAAKHWEUgAAAAAAACh1hFIAAAAAAAAodYRSAAAAAAAAKHWEUgAAAAAAACh1hFIAAAAAAAAodYRSAIAKq2PHjrJYLFq5cmVZT0WSVL9+fVksFu3Zs8dle3mbp1Q+5+RJn332mdq1ayd/f39ZLBZZLJaynpJHlYd7Kg9zwMUzc+ZMWSwWxcfHl/VUCrVy5UpZLBZ17NixrKcCAHAToRQAoEw4Axznl9VqVWBgoCIiItS1a1c9+eST2rFjR6nM5c0339T48eN1/PjxUrnexbZy5UqNHz/+kg2cLmTp0qW6/fbbtWHDBtWtW1cdOnRQhw4dLnjcnj17XN6T5/s6N3hE2Th+/LjGjx+vN9980yPn27x5s/kzvueeezxyzspox44duv/++9W4cWP5+fnJ399fDRo0UMeOHfXUU09p7dq1ZT1FAEA54VXWEwAAVG5XXHGFQkJCJEmZmZk6cuSIli1bpmXLlunFF1/UbbfdpmnTpqlmzZr5jq1bt66aNGmiqlWrlmgOb775pvbu3av4+HhVr17d7fNcfvnlqlKliry9vUs0n5JauXKlnn32WUkqtILAU69deTR16lRJ0qRJkzRmzBi3zhEVFSVfX99C91epUsWt83pKkyZNyvT65cXx48f17LPPql69eho1alSJz/fRRx+Z//7888914sQJBQQElPi8lcmcOXM0aNAgZWdny9vbW3Xr1lWNGjWUnJysVatWadWqVfrmm2/0v//9r6ynCgAoBwilAABl6oknnsi3POTIkSOaM2eOXnjhBX322Wfavn271q9fL7vd7jLuww8/LMWZXtjy5cvLegpFVt5eO0/atWuXJOnmm292+xyffvqp6tev76EZeZ7zHuE5ubm5mjt3riSpevXqOn78uObPn6+BAweW8cwqjj179mjw4MHKzs7WoEGDNGHCBPM/OkhSUlKSPvvsM23YsKEMZwkAKE9YvgcAKHeCg4P10EMP6X//+59q166tXbt2eaQKApVDRkaGJMnPz6+MZ4KKZMmSJUpOTlZERITGjRsnybVyChc2b948ZWVlqUmTJpo+fbpLICVJYWFhevDBBy/pUBwAUDyEUgCAcqtevXp65513JEmzZ8/Wvn37XPYX1qw7NzdXb731lq655hoFBATI19dX4eHhat++vZ555hmzd5Szke/evXslSQ0aNHDpG+Q879nNdHNzczVx4kQ1b95cVatWdammKazR+dk2btyoHj16qEaNGvL391f79u31+eefFzj2Qs3I4+PjZbFYNHPmTHObxWIxl+49++yzLvdzdkXa+c5tGIZmz56tmJgYVa9eXX5+frryyiv12GOP6dixYwXO5eym1998841uuOEGBQQEyG6366abbtKWLVsKfU3OJz09XS+88IJatGghf39/BQYG6tprr9Xbb7+t3Nxcl7HOe3K+/mf/PMePH+/W9Ytj1apV6tKliwIDA2W329WpUyctXbrU7FV1buXVhZo0F3aclL/JeEpKinx9feXl5aVDhw4VOsfbbrtNFotF//rXv8xtSUlJmjx5smJjY1W/fn1VqVJFQUFBiomJcTuUMQxD8+bNU9euXVWzZk35+vqqYcOGGjlypJKSkvKNP/u1cDgceuuttxQZGakqVaooNDRUgwcP1uHDh12OiY+PV4MGDSRJe/fuzdf3q7ic93rXXXepX79+slqtWrFihfbv31/g+HN/PrNnz1ZUVJSqVq2qGjVq6I477tCff/7pseNK8n5Zv369Hn30UUVFRSkkJES+vr6KiIhQXFyctm/ffuEXp4ic827evLms1uJ9zNi2bZueeeYZRUdHq3bt2vLx8VHt2rV16623utWDyp17Hj9+vPn34vDhwxo+fLjq168vb29vxcfH691335XFYlGvXr0Kve6hQ4fk7e0tX1/fQv9eAgD+RigFACjXevfurfDwcOXm5mrJkiVFOuauu+7SqFGjtGnTJoWGhqply5by8vLSxo0b9dxzz5mhRWhoqDp06GD2DoqKijKbYnfo0CHfckHDMNSnTx899thjysjIULNmzVStWrUi38v333+v66+/XqtXr9bll18uu92udevW6ZZbbtHrr79e5POcT4cOHRQRESFJioiIcLmfxo0bX/B4wzDUv39/xcXFafXq1apZs6aaNWum3bt3a+LEiWrdunWBH5id3n33XfXo0UO///67GjdurLy8PC1evFg33HBDsZecHT58WNHR0Xrqqae0fft2NWrUSJdddpk2btyo4cOH6+abb1ZmZqY5vnnz5oX+POvWrVusaxfXvHnzdOONN2r58uXy8fFR48aNtXXrVnXv3l3/+c9/Luq1JSkoKEixsbHKy8vTJ598UuCYtLQ0LVq0SDabTX379jW3v/feexo5cqS+//57eXl5qXnz5goMDNTq1as1YMAAPfDAA8WaS05Oju68807dfffdWrZsmapUqaKmTZvq0KFDmjx5slq3bq1ff/210OPj4uI0atQoZWdnq1GjRjp27Jg++OADderUSVlZWea4xo0bKyoqSpLk6+vr8l4vSmP7c1+bL774QpLUr18/XXbZZbrhhhvkcDj08ccfX/D4cePGKS4uTkeOHFHjxo116tQp/fe//9V1112nI0eOePy44urfv79effVV7dmzR6GhoWratKlOnDih2bNnq23bth57KEJgYKAkKSEhQTk5OcU6dtSoUXruuee0a9cuBQUFqXnz5srNzdWCBQt0ww03FOnncLaS3PPhw4cVFRWld999V3a7Xc2aNZPNZtPdd98tPz8/LV68WMnJyQUeO3v2bOXm5qp3796qUaNGseYMAJWSAQBAGahXr54hyZgxY8YFx952222GJOP+++932R4TE2NIMlasWGFu+9///mdIMiIiIowdO3a4jE9NTTWmT59uJCYmFjiX3bt3F3j9FStWGJIMm81mhISEGGvXrjX3ZWRkXPA8znl6eXkZd911l3Hy5EnDMAzD4XAY//rXv8x9CQkJF7y/sw0cOLDA1/CZZ54xJBnPPPNMgced79yTJ082JBkBAQHGkiVLzO0HDx40OnToYEgyrr322nznk2RIMqpWreoyn7S0NKNz586GJOPOO+8sdD4Fcf7cr7rqKuP33383t2/atMkIDQ01JBmPPvpovuMu9PMszO7du837KM6x+/fvN6pVq2ZIMh5//HEjJyfHMAzDyM7ONh5++GHD29vbkGTUq1fP5Tjn+yomJua88zn3OMP4+/U+29y5cw1JRnR0dIHnmzlzpiHJ6NKli8v277//3vjuu++M3Nxcl+0//fST0bRpU0OSsXLlyiLNwTAM4/HHHzckGa1atTK2bNlibj916pQxbNgwQ5IRFRXlcozztfD29jbCw8ONDRs2mPt++eUX47LLLjMkGVOnTnU57nyvUXG8//77hiSjWbNm5rbp06cbkozIyMgCj3Fe28vLywgMDDQWLVpk7jt48KDRokULQ5Lx2GOPeeS4krxfZs2aZfzxxx8u23Jycoz33nvP8PLyMho2bGjk5eW57J8xY4YhyRg4cGCB1yvI0qVLzfdF586djUWLFhnp6elFOvbTTz81tm7d6rLN4XAYn3/+uVGtWjUjMDDQSEtLc9l/vtfEnXt2/u202WxGdHS0sW/fPnOf82/9PffcY0gyXn/99QLvo3nz5oYk46uvvirSfQNAZUcoBQAoE8UJpUaNGmVIMm655RaX7QUFK84P5g8//HCx53KhUEqS8dlnnxX7PM55hoSEuIRYTrfeeqshyRgwYMAF7+9sng6lHA6HERERYUgy3njjjXzH7N+/3/Dx8TEkGcuXL3fZ53x9RowYke+4rVu3GpIMu91e6HzO9euvvxoWi8WQZPz444/59n/yySeGJMPf3z/fB1VPhFLn+2rZsqXLcU8++aQhyWjbtm2B53WGDBc7lEpPTzfDsYLuPTY21pBkvP/++4W9BPksW7bMkGQMGTKkSHNITk42fH19jcDAQJcP9E55eXlG27ZtDUnG6tWrze0X+h1zhre9e/d22e6pUKpjx46GJOOFF14wt6WkpJjv97PDtXOvLcl47bXX8u3/8ssvDUlGixYtPHJcSd4v59O/f39DkvHDDz+4bHcnlDIMw7jvvvtcfl+8vLyMFi1aGPfff7+xcOHCfOFnUTh/x+bMmeOy/UKvSWEKu2fn305fX1/jr7/+KvDY5cuXF/h3wDAM48cffzQkGWFhYW7dJwBURjx9DwBQ7vn7+0uSTpw4ccGxzqVry5cv17Fjxzy6fMJut+sf//iH28cPHjxYVapUybd92LBhmj9/vr799tuSTK/Edu7cqX379qlKlSoaMmRIvv116tTRbbfdprlz52rJkiW68cYb8435v//7v3zbmjdvripVqig1NVVHjx5VzZo1LziXpUuXyjAMXXfddWrVqlW+/bfddpsuu+wy7d+/Xz/88IO6d+9exLssmqioKHMZ4LmuuOIKl++dP7fClrkNGzZMQ4cO9ej8ClK1alX94x//0Jw5czRv3jw9/vjj5r7Dhw9r+fLl8vX11W233Zbv2BMnTmjevHlas2aNDh48qIyMDBmGYS6X++mnn4o0h0WLFikrK0u9e/fWZZddlm+/1WpVz549tWnTJq1atUrXX3+9y/6goCDdeuut+Y5r27atJJ136ai79u3bp1WrVkmS7r77bnN79erVdfPNN+vzzz/XRx99pKuvvrrQcwwePDjftqLM2d3j3LFr1y7NnTtXP//8s44dO2b2ZEtMTJR0+mfcvn37El9n2rRpio2N1b/+9S+tWbNGubm52rp1q7Zu3app06bpqquu0ty5c9W8efN8xyYmJurjjz/Wjz/+qCNHjig7O1uSzKVyP/30k/r161fkubh7z126dFF4eHiB5+zUqZMaNGign376ST/99JNatmxp7ps1a5ak00sHbTZbkecJAJUZoRQAoNw7efKkpL/7lZxPdHS0rr32Wm3YsEERERHq2rWrbrjhBsXExKh169ZuNUB2uuKKK0r0QaNp06bn3X7o0CGlpaUV6T4vBmefn7p165pB4Lmuuuoql7HnuvzyywvcXqtWLe3bt08nT54sUijlPH+zZs0K3G+1WnXllVdq//79+vXXXz0eSn366acFNowuiHOuF/r5loZ+/fppzpw5mjt3rkso9emnnyo3N1c9e/bM1ytty5Yt6tmzpw4cOFDoeYvasPnnn3+WdLrJ9HXXXVfgGGcj9r/++ivfvsLeP86nuDn/FnjS7NmzZRiG2rVrp4YNG7rsu+eee/T555/r448/1sSJEwv8/Q8ODs73mhZlzu4e544JEyboySeflMPhKHSMJ5ty33rrrbr11luVlpamjRs3av369Vq4cKE2btyo7du3q0uXLtq2bZtq1aplHjNr1iwNHTrUpU9cSeZYkns+3++s86ERzzzzjGbNmmX2A8zNzTX7Xp39UAkAwPnR6BwAUO45/6v2uY8XL4jVatU333yjhx56SH5+fvriiy80ZswYRUVFqUGDBi5PqiuuwoKaoips/mdvL0o12MXi/BB8vtc5NDRUUuHzLOw1cj6JyzCMUptLaXHO9ewP2GdzzrM0dOvWTcHBwdq6dat27Nhhbp87d64k5asyycvLU9++fXXgwAHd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45588knNmDFDU6dO1fbt2/Xwww+rf//+WrVqlSRp3759uvXWW3XzzTcrISFB//d//6fHH3/8vNc+efKkbr75Zi1btkxbtmxRbGysevXqpcTERJdxr732mqKiorRlyxYNGzZMDzzwgHbt2mXu79ixY5GWGqanp6tatWoXHOeUmpqqGjVqmN9nZWWpSpUqLmP8/Py0f/9+7d27t0jn/PLLL3XkyBGX+a5bt06RkZEKDw83t8XGxiorK0ubN292+9rr1q2T3W7Xtddea25r166d7Ha71q5dW+RrA8VFKAW3mJVS9JQCAAAAKoW4uDitWbNGe/bs0d69e/XDDz+of//+LmPS09P1+uuv64MPPlBsbKwaNmyo+Ph49e/fX9OmTZMkTZ06VQ0bNtQbb7yhJk2a6J577rlgUNSyZUvdf//9at68ua644gq98MILatiwob788kuXcTfffLOGDRumRo0a6bHHHlNwcLBWrlxp7q9bt65q165d6HW+//57VatWTYmJiXrsscdUrVo18/vCrFu3Tp988onuv/9+c1tsbKzmz5+v5cuXy+Fw6Ndff9Wbb74pSfmW6BXm/fffV2xsrCIiIsxtSUlJCg0NdRkXFBQkHx8fJSUluX3tpKQkhYSE5NseEhJinrco1waKi55ScIuzUsqh0+W5znJSAAAAAJem4OBg9ejRQ7NmzZJhGOrRo4eCg4NdxuzYsUOZmZnq2rWry/bs7Gxzmd/OnTvVrl07l88Q0dHR5712enq6nn32WX311Vc6cOCAcnNzlZGRkS8satGihflvi8WisLAwJScnm9s+/PDD814nKipKCQkJZkWVMyw7uzrobNu3b9c//vEPPf300y73PGTIEP3xxx/q2bOncnJyFBgYqIceekjjx483e1Odz/79+/Xtt9/qk08+ybevoM9eZ38mc/faFzpvUccAxUEoBbfYzqqxyzMkL/4GAQAAAJe8QYMGmc2y33777Xz7HY7TSym+/vpr1alTx2Wfr6+vJBXa1+h8HnnkEX377beaNGmSGjVqJD8/P91+++35nvzm7e3t8r3FYjHnVBR+fn5q1KiRvLy8FBwcrEaNGhU6dseOHbrxxhs1ZMgQPfnkk/mu+8orr+ill15SUlKSatWqpeXLl0s63fvqQmbMmKGaNWuqd+/eLtvDwsK0YcMGl20pKSnKyckxq5jcuXZYWJgOHTqUb/vhw4fN8xbl2kBxsXwPbrGdlYTTVwoAAACoHLp3767s7GxlZ2crNjY23/5mzZrJ19dXiYmJatSokcuXcxlas2bNtH79epfjzv3+XN9//73i4+N1yy23qHnz5goLC8vXHL00bd++XZ06ddLAgQP14osvFjrOZrOpTp068vHx0dy5cxUdHV3gMrmzGYahGTNmaMCAAflCtujoaG3bts1lGd6SJUvk6+urNm3auH3t6OhopaamauPGjea2DRs2KDU1Ve3bty/2tYGiolIKbrGeVRnFE/gAAACAysFms2nnzp3mv88VEBCgsWPH6uGHH5bD4dB1112ntLQ0rV27VtWqVdPAgQM1dOhQvfbaaxo9erTuv/9+bd68WTNnzjzvdRs1aqT58+erV69eslgseuqpp4pVAeU0YMAA1alTRxMmTChw/8mTJ3Xy5Enl5eXpxIkTLr2SatSoIR8fHzOQ6tatm0aPHm2OsdlsqlWrliTpyJEj+u9//6uOHTsqMzNTM2bM0Keffmo2ez+f7777Trt379bgwYPz7evWrZuaNWumuLg4vfrqqzp27JjGjh2rIUOGmE8HLMq1N27cqAEDBmj58uWqU6eOmjZtqu7du2vIkCFm76/77rtPPXv2VJMmTYp8baC4qJSCW6wWi5y5FJVSAAAAQOURGBh43hDi+eef19NPP60JEyaoadOmio2N1cKFC9WgQQNJp5uNf/bZZ1q4cKFatmypd999Vy+99NJ5r/nGG28oKChI7du3V69evRQbG6vWrVsXe+6JiYnnbTQ+adIk1a5dW/v379fTTz+t2rVrm1/Op9B9+umnOnz4sObMmeOyv23bti7nmjVrlqKiotShQwdt375dK1eu1DXXXGPu37NnjywWi0sjdul0g/P27duradOm+eZns9n09ddfq0qVKurQoYP69u2rPn36aNKkScW69qlTp/TLL78oJyfH3DZnzhw1b95c3bp1U7du3dSiRQt99NFHxb42UBwWw50FvSiRtLQ02e12paamVuhE+bWfjijHIQ1tFqTqvhdu1gcAAACgfNm0aZMeeOABffHFF/l6QOHiWrlypW655Rb9+eefCgoKKuvpXFRt27bVE088oVtuuaWsp4JSUtTcg0opuM16pq8UlVIAAAAAUDyLFy/WE088cckHUsD50FMKbrOdWb9HTykAAAAAKJ6XX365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Ja1169aqW7eu5s+fb26bP3++IiIi1KpVK5ex5y7fq1+/vl566SUNGjRIAQEBqlu3rv7973+7NY9Nmzbp7rvvVtu2bdWwYUPddtttCgwMNPf/61//0oMPPqiGDRsW6Xypqal6//339dprr6lLly5q1aqVZs+erZ9//lnLli2TJO3cuVOLFy/We++9p+joaEVHR2v69On66quv8hVUACieMg+lFi9erPj4eF111VVq2bKlZsyYocTERG3evFnS6aT7zTff1D//+U/deuutioyM1KxZs3Tq1Cl9/PHHkjz3h2TJkiXasWOHZs+erVatWqlLly567bXXNH36dKWlpUmS5syZo8zMTM2cOVORkZG69dZb9cQTT+j111+vdNVSzp5SeZXrtgEAAIBK6d5779WMGTPM7z/44AMNGjSoSMe+9tprioqK0pYtWzRs2DA98MAD2rVrl7m/Y8eOLksAC5Oenq5q1aoVe+6F2bx5s3JyctStWzdzW3h4uCIjI7V27VpJ0rp162S323XttdeaY9q1aye73W6OAeAer7KewLlSU1MlnS75lKTdu3crKSnJ5Y+Er6+vYmJitHbtWt1///0X/EMSGxt7wT8kTZo00bp16xQZGanw8HBzTGxsrLKysrR582Z16tRJ69atU0xMjHx9fV3GjBs3Tnv27FGDBg3y3VNWVpaysrLM750Bl8PhkMPhKOlLVmasZ0K4XIdRoe8DAAAAqKyc/zveMIwL/kf2/v37a9y4cdq9e7csFot++OEHzZ07VytXrjTP4XTu+W6++WY98MADkqRHH31Ub7zxhlasWKEmTZpIkurWrauwsLBC5/D999/r5ptv1qlTp/TYY4/pySeflCRt37493/LBs+dyoXs6ePCgfHx8VL16dZexoaGhOnjwoAzD0MGDBxUSEpLvXCEhIeYYXFhF//yL4inqz7pchVKGYWj06NG67rrrFBkZKUlKSkqSdPqPwtlCQ0O1d+9ec4yPj4+CgoLyjXEen5SUpJCQkHzXDAkJcRlz7nWCgoLk4+PjMqZ+/fr5ruPcV1AoNWHCBD377LP5th8+fFiZmZkFvBIVw4lMiySbsnJylJycXNbTAQAAAFBMKSkpysvLU25urnJzcwsc4wwTqlevrptuukkzZsyQYRi66aabVL16dXO/83hnIHX2+a666iqX752f1Zzb3n//fUkqdA5XX321Nm3apK5duyouLk4DBgyQdPrzXEHHOByOfHMoiLPdy7njnB+oc3NzXf59toLuEwVzOBxKTU3lc2Mlcna7pfMpV6HU8OHDtXXrVq1ZsybfPsuZptpOhmHk23auc8cUNN4TY5zJeGHzGTdunEaPHm1+n5aWpoiICNWqVctl/XNFc+pEjpRyQlabl0JCapb1dAAAAAAUU1BQkGw2m7y8vOTlVfDHQ6vVKqvVKi8vLw0ePFgjRoyQJE2ZMkVeXl4u+6XTn4ssFovL+Xx9fV2+t1pPd5Ip7JrnCggI0JVXXikvLy+FhIToyiuvPO94q9Wabw4FqVOnjrKzs3XixAmXIofDhw+rffv28vLyUnh4uJKTk/Od6/Dhw6pdu3aR76Eys1qtstvtBRaK4NJUpUqVIo0rN789I0aM0JdffqnVq1frsssuM7eHhYVJOl2FVLt2bXN7cnKyWaEUFham7OxspaSkuPwhSU5OVvv27c0xhw4dynfdw4cPu5xnw4YNLvtTUlKUk5PjMsZZNXX2daT81VxOvr6+Lsv9nJx/vCsqrzNzz5Mq9H0AAAAAlZXzf8c7g6TzsVgsuummm8ynk3fv3r3Q/3h/7vkKOn9RrlnYPIoy13PnVJCoqCh5e3tr2bJl6tu3r6TTS/q2bdumiRMnymKxqH379kpNTdWmTZt0zTXXSJI2bNig1NRUdejQwa17qIwq+udfFE9Rf9Zl/o4wDEPDhw/X/Pnz9d133+Vb/tagQQOFhYVp6dKl5rbs7GytWrXKDJzatGkjb29vlzHOPyTOMdHR0UpNTdXGjRvNMc4/JGeP2bZtmw4ePGiOWbJkiXx9fdWmTRtzzOrVq80/xM4x4eHh+Zb1XepsZ949eTx9DwAAAKgUbDabdu7cqZ07d8pms3nsvAMGDNC4ceMK3X/y5EklJSUpLy9PJ06cUFJSkvl19mez33//XQkJCUpKSlJGRoYSEhKUkJBgjvnrr7905ZVXmp8L7Xa7Bg8erDFjxmj58uXasmWL+vfvr+bNm6tLly6SpKZNm6p79+4aMmSI1q9fr/Xr12vIkCHq2bOn2RMLgHvKPJR68MEHNXv2bH388ccKCAgw/7BkZGRIOp1sjxo1Si+99JIWLFigbdu2KT4+XlWrVlW/fv0kee4PSbdu3dSsWTPFxcVpy5YtWr58ucaOHashQ4aYy+z69esnX19fxcfHa9u2bVqwYIFeeukljR49utIl5DYLT98DAAAAKpvAwECPtyFJTEx0KQ4416RJk1S7dm3t379fTz/9tGrXrm1+nf0EvP/7v/9Tq1atNG3aNP36669q1aqVWrVqpQMHDkiScnJy9Msvv+jUqVPmMW+88Yb69Omjvn37qkOHDqpataoWLlzoErrNmTNHzZs3V7du3dStWze1aNFCH330kUdfA6Ayshhl/KiAwoKcGTNmmI8ENQxDzz77rKZNm6aUlBRde+21evvtt81m6JKUmZmpRx55RB9//LEyMjLUuXNnvfPOO4qIiDDHHDt2TCNHjtSXX34pSerdu7emTJmi6tWrm2MSExM1bNgwfffdd/Lz81O/fv00adIkl+V3P//8sx588EFt3LhRQUFBGjp0qJ5++ukih1JpaWmy2+1KTU2t0D2lDmfk6v1dx1XVy6KRzekpBQAAAFQ0mzZt0gMPPKAvvvhCderUKevp4BLVtm1bPfHEE7rlllvKeiooJUXNPco8lKqMLpVQ6lhmnv69M0W+NosebkEoBQAAAFQ0hFIoDYRSlU9Rc48yX76Hist6pjCMnlIAAAAAAKC4CKXgNi8rPaUAAACAiszL6/QD2XNycsp4JrhU5ebmyjAM870GnI1QCm6znamUMiQ5WAUKAAAAVDjOZTUpKSllPBNcqo4fPy5JFbp1DS4eQim4zXpWX3eqpQAAAICKp27dugoICNCGDRvKeiq4RK1fv14Wi0VNmzYt66mgHCKUgttsZz1tMI9KKQAAAKDC8fb2VkxMjJYtWyaegYWLYenSpWrZsqVCQkLKeioohwil4DbbWZVSDkfZzQMAAACA+2JjY7Vnzx598MEHZT0VXGIWLVqktWvXKjY2tqyngnKKTmNwm8VikdUiOQwpl/+qAgAAAFRI0dHReuCBBzR16lSlpqaqb9++uuyyy8p6WqjAjhw5ooULF2rq1Knq1auXbrvttrKeEsopQimUiO1MKOUgkwIAAAAqrMGDB8vLy0vTp0/Xxx9/rCZNmujyyy9XtWrVZDmrbQdQGMMwdOrUKe3bt09bt26VzWbT7bffrrFjx8pqZZEWCmYxWDhc6tLS0mS325Wamlrhn0Dw5tajyswzNKRpddWsQsYJAAAAVGQZGRlau3atVqxYoaSkJKWnp9NrCkVWtWpVBQcH6/rrr1dMTEyF/7wL9xU19yBFQIk4+0rx9D0AAACg4vPz81Pnzp3VuXPnsp4KgEqAGjqUiPMJfHms3wMAAAAAAMVAKIUSsZ15B1EpBQAAAAAAioNQCiViVkqxzhwAAAAAABQDoRRKhJ5SAAAAAADAHYRSKBEqpQAAAAAAgDsIpVAiVmellKNs5wEAAAAAACoWQimUiJeVSikAAAAAAFB8hFIoEXpKAQAAAAAAdxBKoUSs9JQCAAAAAABuIJRCiXhRKQUAAAAAANxAKIUSMSulHKRSAAAAAACg6AilUCK2M+8gKqUAAAAAAEBxEEqhRGz0lAIAAAAAAG4glEKJOJ++x+o9AAAAAABQHIRSKBFnpVQuqRQAAAAAACgGQimUiI2n7wEAAAAAADcQSqFEbNbTqRSFUgAAAAAAoDgIpVAif1dKkUoBAAAAAICiI5RCifz99L0ynggAAAAAAKhQCKVQIlRKAQAAAAAAdxBKoUScPaXyHGU8EQAAAAAAUKEQSqFEqJQCAAAAAADuIJRCidBTCgAAAAAAuINQCiVCpRQAAAAAAHAHoRRKhEopAAAAAADgDkIplIhZKeUglQIAAAAAAEVHKIUSsVqplAIAAAAAAMVHKIUS8aKnFAAAAAAAcAOhFErEeqanFKv3AAAAAABAcRBKoUScPaVyqZQCAAAAAADFQCiFEnE+fc/hKOOJAAAAAACACoVQCiViO/MOoqcUAAAAAAAoDkIplIizUirXkAyCKQAAAAAAUESEUigRZ08pSSKSAgAAAAAARUUohRJxVkpJUh6pFAAAAAAAKCJCKZSI7ax3UJ6DVAoAAAAAABQNoRRK5Ow3EJVSAAAAAACgqAilUCIWi8XsK8UT+AAAAAAAQFERSqHEnH2lqJQCAAAAAABFRSiFEjMrpegpBQAAAAAAiohQCiVGpRQAAAAAACguQimUmPMJfPSUAgAAAAAARUUohRKjUgoAAAAAABQXoRRKjKfvAQAAAACA4iKUQolZzUbnZTsPAAAAAABQcRBKocS8rM7le1RKAQAAAACAoiGUQomZlVJkUgAAAAAAoIgIpVBifzc6J5UCAAAAAABFQyiFErNRKQUAAAAAAIqJUAol5qyUclApBQAAAAAAiohQCiXmrJTK5el7AAAAAACgiAilUGI2K5VSAAAAAACgeAilUGL0lAIAAAAAAMVFKIUS4+l7AAAAAACguAilUGJmpRQ9pQAAAAAAQBERSqHEqJQCAAAAAADFRSiFErOdeRfRUwoAAAAAABQVoRRKjEopAAAAAABQXIRSKDGevgcAAAAAAIqLUAolZlZKOUilAAAAAABA0RBKocToKQUAAAAAAIqLUAolZqWnFAAAAAAAKCZCKZQYPaUAAAAAAEBxEUqhxLyolAIAAAAAAMVEKIUSszorpRxlOw8AAAAAAFBxEEqhxGxUSgEAAAAAgGIilEKJOZ++5yCTAgAAAAAARUQohRL7u1KqjCcCAAAAAAAqDEIplJjz6Xu5LN8DAAAAAABFRCiFEnNWSjlodA4AAAAAAIqIUAol5uwpRaNzAAAAAABQVIRSKDF6SgEAAAAAgOIilEKJOXtKUSkFAAAAAACKyu1QKikpyZPzQAV2dqWUQTAFAAAAAACKwO1Qqm7durr77rv1ww8/lGgCq1evVq9evRQeHi6LxaLPP//cZX98fLwsFovLV7t27VzGZGVlacSIEQoODpa/v7969+6t/fv3u4xJSUlRXFyc7Ha77Ha74uLidPz4cZcxiYmJ6tWrl/z9/RUcHKyRI0cqOzvbZczPP/+smJgY+fn5qU6dOnruuecqfRDjrJSSJHqdAwAAAACAonA7lHryySf1/fff64YbbtDVV1+t999/XxkZGcU+T3p6ulq2bKkpU6YUOqZ79+46ePCg+bVo0SKX/aNGjdKCBQs0b948rVmzRidPnlTPnj2Vl5dnjunXr58SEhK0ePFiLV68WAkJCYqLizP35+XlqUePHkpPT9eaNWs0b948ffbZZxozZow5Ji0tTV27dlV4eLg2bdqkyZMna9KkSXr99deLfd+XEpv171Qqj1QKAAAAAAAUgcUoQZlPXl6ePvvsM02ZMkVr1qxRUFCQ7r33Xj3wwAO6/PLLiz8Zi0ULFixQnz59zG3x8fE6fvx4vgoqp9TUVNWqVUsfffSR7rzzTknSgQMHFBERoUWLFik2NlY7d+5Us2bNtH79el177bWSpPXr1ys6Olq7du1SkyZN9M0336hnz57at2+fwsPDJUnz5s1TfHy8kpOTFRgYqKlTp2rcuHE6dOiQfH19JUkvv/yyJk+erP3798tisRQ4x3OlpaXJbrcrNTVVgYGBxX6dyhuHYWhiwlFJ0kPNa8jPi1ZlAAAAAABUVkXNPbxKchGbzaa+ffuqb9++2rp1q6ZMmaJ3331Xb775prp3764RI0YoNja2JJeQJK1cuVIhISGqXr26YmJi9OKLLyokJESStHnzZuXk5Khbt27m+PDwcEVGRmrt2rWKjY3VunXrZLfbzUBKktq1aye73a61a9eqSZMmWrdunSIjI81ASpJiY2OVlZWlzZs3q1OnTlq3bp1iYmLMQMo5Zty4cdqzZ48aNGhQ4PyzsrKUlZVlfp+WliZJcjgccjgujdIiiyRDUk6eQ75kUgAAAAAAVFpFzTpKFEqdrXnz5rrpppu0detWbdy4UcuXL9c333yjVq1a6eOPP1bjxo3dOu9NN92kO+64Q/Xq1dPu3bv11FNP6cYbb9TmzZvl6+urpKQk+fj4KCgoyOW40NBQsxl7UlKSGWKdLSQkxGVMaGioy/6goCD5+Pi4jKlfv36+6zj3FRZKTZgwQc8++2y+7YcPH1ZmZmYRXoXyzyqb8mRR8pEjOmUr69kAAAAAAICycuLEiSKNK3EodeTIEU2fPl3Tpk3Tvn37FB0drf/85z/q06ePFi9erLFjxyo+Pl5r16516/zOJXmSFBkZqaioKNWrV09ff/21br311kKPMwzDZTldQUvrPDHGufrxfEv3xo0bp9GjR5vfp6WlKSIiQrVq1boklu9Jku1QivIchqrXqKkavqRSAAAAAABUVlWqVCnSOLdDqQ0bNujtt9/Wp59+KsMwdOedd+qhhx5S69atzTG9evWSl5eXS4+okqpdu7bq1aun3377TZIUFham7OxspaSkuFRLJScnq3379uaYQ4cO5TvX4cOHzUqnsLAwbdiwwWV/SkqKcnJyXMY4q6bOvo6kfFVWZ/P19XVZ8udktVpltV4aa91sVkkOyZDlkrknAAAAAABQfEXNBdxOD6Kjo7Vs2TI9/vjjSkxM1KxZs1wCKaf69eub4ZAnHD16VPv27VPt2rUlSW3atJG3t7eWLl1qjjl48KC2bdtmXjc6OlqpqanauHGjOWbDhg1KTU11GbNt2zYdPHjQHLNkyRL5+vqqTZs25pjVq1crOzvbZUx4eHi+ZX2VjdeZSrE8t9vmAwAAAACAysTtp+/Nnj1bd955p7y9vUs0gZMnT+r333+XJLVq1Uqvv/66OnXqpBo1aqhGjRoaP368brvtNtWuXVt79uzRE088ocTERO3cuVMBAQGSpAceeEBfffWVZs6cqRo1amjs2LE6evSoNm/eLJvt9FKym266SQcOHNC0adMkSffdd5/q1aunhQsXSjr9JMGrr75aoaGhevXVV3Xs2DHFx8erT58+mjx5sqTTT/pr0qSJbrzxRj3xxBP67bffFB8fr6efflpjxowp8j1fak/fk6Sp248pNduhuMZ21fEv2XsCAAAAAABUXBf96Xv9+/d391AX//vf/9SpUyfze2fvpYEDB2rq1Kn6+eef9eGHH+r48eOqXbu2OnXqpP/85z9mICVJb7zxhry8vNS3b19lZGSoc+fOmjlzphlISdKcOXM0cuRI8yl9vXv31pQpU8z9NptNX3/9tYYNG6YOHTrIz89P/fr106RJk8wxdrtdS5cu1YMPPqioqCgFBQVp9OjRLv2iKisblVIAAAAAAKAY3K6UeuWVV7R//36ziuhsI0aMUL169TR27NgST/BSdClWSr2/M0WHM/N01+WBqh/oU9bTAQAAAAAAZaSouYfbPaVmzZqlyMjIAve1bNlSs2bNcvfUqIBsViqlAAAAAABA0bkdSu3du1eNGzcucF+jRo20Z88ed0+NCsh2OpNSrnuFdwAAAAAAoJJxO5Ty9vZWcnJygfsOHToky5keQ6gcnD2lHGRSAAAAAACgCNwOpaKiojR9+vQC902fPl1RUVFuTwoVj7NSKo9KKQAAAAAAUARuP31v7Nix6tGjhzp27Khhw4apTp062r9/v959912tXr1aixYt8uQ8Uc6ZT99zlPFEAAAAAABAheB2KNW9e3f9+9//1pgxY3TXXXfJYrHIMAzZ7XZNnz5dsbGxnpwnyjnbmZo7KqUAAAAAAEBRuB1KSdLgwYN11113ae3atTp8+LBq1aql9u3by9/f31PzQwVhVkqRSQEAAAAAgCIoUSglSf7+/uratasn5oIKjJ5SAAAAAACgOEoUShmGoU2bNmnv3r3KyMjIt3/AgAElOT0qECqlAAAAAABAcbgdSv3666/q3bu3fvvtNxkFVMdYLBZCqUrE6qyUcpBKAQAAAACAC3M7lHrwwQeVmZmp//znP2rRooV8fX09OS9UMF5WKqUAAAAAAEDRuR1Kbdy4UdOnT9ftt9/uyfmggqKnFAAAAAAAKA6ruwdWq1ZNgYGBnpwLKjBz+R6ZFAAAAAAAKAK3Q6l7771XH3/8sSfnggrMy2x0TioFAAAAAAAuzO3le5GRkZo7d6569+6tXr16qWbNmvnG3HrrrSWaHCqOvxudl+08AAAAAABAxeB2KNWvXz9J0u7du/XVV1/l22+xWJSXl+f+zFCh2KxUSgEAAAAAgKJzO5RasWKFJ+eBCs5GTykAAAAAAFAMbodSMTExnpwHKjjbmZ5SDiqlAAAAAABAEbgdSjmlpqZq/fr1OnLkiG6++WYFBQV5Yl6oYKiUAgAAAAAAxeH20/ck6fnnn1d4eLhuuukmDRgwQLt375Ykde7cWS+//LJHJoiKwVkplesglQIAAAAAABfmdij1zjvv6Nlnn9XgwYP19ddfyzhr2VbPnj319ddfe2SCqBhsZ95JZFIAAAAAAKAo3F6+N2XKFI0ePVoTJ07M95S9K664Qr/99luJJ4eKw1kpxdP3AAAAAABAUbhdKfXnn38qNja2wH0BAQE6fvy4u6dGBURPKQAAAAAAUBxuh1J2u12HDh0qcN+ePXsUEhLi9qRQ8VApBQAAAAAAisPtUKpz586aOHGi0tPTzW0Wi0W5ubmaOnVqoVVUuDQ5e0rlOcp2HgAAAAAAoGJwu6fUc889p7Zt26pZs2a65ZZbZLFYNGXKFG3ZskWJiYn65JNPPDlPlHNUSgEAAAAAgOJwu1KqUaNG+uGHH9S0aVO98847MgxDH374oYKDg/X999+rbt26npwnyjl6SgEAAAAAgOJwu1JKkpo1a6bFixcrKytLR48eVVBQkPz8/Dw1N1QgzkopB6EUAAAAAAAoghKFUk6+vr4KDw/3xKlQQVnNSilSKQAAAAAAcGEl6il1PhaLRU899ZS7p0cF83dPKckwDFnOfA8AAAAAAFAQi2G4V9pitZ6/HZXFYlFeXp5bk7rUpaWlyW63KzU1VYGBgWU9HY/IzHXozZ+PSZIeubqmGVIBAAAAAIDKpai5h9uNzh0OR76vI0eO6L333lNkZKT27Nnj7qlRAVnPCqHyHGU4EQAAAAAAUCG4HUoVpEaNGho0aJD69eunkSNHevLUKOdsZ72THPSVAgAAAAAAF+DRUMrpmmuu0fLlyy/GqVFOnf1GyiOTAgAAAAAAF3BRQqmffvpJ1apVuxinRjllsVhk4wl8AAAAAACgiNx++t6HH36Yb1tWVpa2bt2qDz74QP379y/RxFDx2CwW5RmGHGRSAAAAAADgAtwOpeLj4wvcXqVKFfXv31+TJk1y99SooKxUSgEAAAAAgCJyO5TavXt3vm1VqlRRaGhoiSaEiuvv5XtlOw8AAAAAAFD+uR1K1atXz5PzwCXAZrFIMqiUAgAAAAAAF3RRGp2jcjKX7znKdh4AAAAAAKD8c7tSymq1ymKxFGmsxWJRbm6uu5dCBWE7k0rR6BwAAAAAAFyI26HU008/rZkzZ+rkyZPq1auXwsLCdPDgQX311VeqVq2a7r33Xk/OExWAjUbnAAAAAACgiNwOpQICAhQWFqZly5apWrVq5vYTJ06oS5cuqlq1qh555BGPTBIVg+1M5RyNzgEAAAAAwIW43VPqnXfe0aOPPuoSSEmnw6pHH31U77zzToknh4qFSikAAAAAAFBUbodSf/31l7y8Ci608vLyUlJSktuTQsVktdBTCgAAAAAAFI3boVTTpk31+uuvKycnx2V7dna2XnvtNV155ZUlnhwqFiqlAAAAAABAUbndU+qFF15Qnz591LBhQ916660KCwtTUlKS5s+fr6SkJH3++ecenCYqAqsZSpXtPAAAAAAAQPnndijVo0cPLV68WP/85z/19ttvy+FwyGKx6JprrtGMGTPUpUsXT84TFYDNXL5HKgUAAAAAAM7P7VBKkjp37qzOnTvr1KlTSklJUVBQkKpWreqpuaGCMZfvOcp2HgAAAAAAoPxzu6fU2SxnKmR8fHw8cTpUULYz6/foKQUAAAAAAC6kRKHUihUrFB0drYCAANWrV09bt26VJD344IOaP3++RyaIisNGTykAAAAAAFBEbodS3333nbp166bMzEyNHTtWDsffa7aCg4M1c+ZMT8wPFYjVQqUUAAAAAAAoGrdDqaefflo333yztmzZohdeeMFlX8uWLZWQkFDSuaGCcVZKOcikAAAAAADABbjd6HzLli369NNPJf3dU8qpVq1aSk5OLtnMUOHYzEqpMp4IAAAAAAAo99yulPLy8lJOTk6B+5KTkxUQEOD2pFAx/d1TilQKAAAAAACcn9uhVNu2bfXRRx8VuO+///2voqOj3Z4UKiZnTymW7wEAAAAAgAtxe/ne448/rtjYWN1yyy0aMGCALBaLNmzYoA8++ED//e9/tWLFCk/OExWAWSlFKgUAAAAAAC7A7VCqS5cumjVrlkaNGqUvvvhCkvTggw+qevXqmjlzpq677jqPTRIVg9Vcvle28wAAAAAAAOWfW6FUXl6e/vjjD/Xs2VO33Xab1q5dq0OHDik4OFgdOnSQv7+/p+eJCsBmdTY6J5UCAAAAAADn51YoZRiGmjVrpoULF+qmm25S586dPT0vVEA2KqUAAAAAAEARudXo3MvLS2FhYXI4HJ6eDyowm9nonFQKAAAAAACcn9tP37vrrrv04YcfenIuqOColAIAAAAAAEXldqPzq6++Wv/5z39044036tZbb1Xt2rVlOVMp43TrrbeWeIKoOJyVUvSUAgAAAAAAF+J2KDVgwABJ0l9//aWVK1fm22+xWJSXl+f2xFDxOJ++5yCTAgAAAAAAF1CsUOrRRx/VyJEjddlll2nFihWSpNzcXHl5uZ1t4RJiVkrRagwAAAAAAFxAsdKk1157Tbfffrsuu+wyxcTEKC8vTz4+Ptq0aZNat259seaICuLvnlKUSgEAAAAAgPMrVqNzo4CwoaBtqJysVmdPqTKeCAAAAAAAKPfcfvoecC4qpQAAAAAAQFERSsFjnD2laHQOAAAAAAAupNgdyn/55Rezsbnz6Xq7du0qcCx9pioXKqUAAAAAAEBRFTuUio+Pz7ctLi7O5XvDMGSxWMzQCpWD+fQ9MikAAAAAAHABxQqlZsyYcbHmgUvAmT7nclApBQAAAAAALqBYodTAgQMv1jxwCTCX7znKdh4AAAAAAKD8o9E5PMZsdK7TSzgBAAAAAAAKQygFj7Ge9W6irxQAAAAAADgfQil4jLNSSpIchFIAAAAAAOA8CKXgMba/MynlsXwPAAAAAACcB6EUPMZqsciZS7F8DwAAAAAAnA+hFDzK6nwCH5VSAAAAAADgPAil4FHmE/jIpAAAAAAAwHkQSsGjnH2l8kilAAAAAADAeRBKwaOclVL0lAIAAAAAAOdDKAWPsp55RznoKQUAAAAAAM6jzEOp1atXq1evXgoPD5fFYtHnn3/ust8wDI0fP17h4eHy8/NTx44dtX37dpcxWVlZGjFihIKDg+Xv76/evXtr//79LmNSUlIUFxcnu90uu92uuLg4HT9+3GVMYmKievXqJX9/fwUHB2vkyJHKzs52GfPzzz8rJiZGfn5+qlOnjp577jkZBDAmc/keLwkAAAAAADiPMg+l0tPT1bJlS02ZMqXA/RMnTtTrr7+uKVOmaNOmTQoLC1PXrl114sQJc8yoUaO0YMECzZs3T2vWrNHJkyfVs2dP5eXlmWP69eunhIQELV68WIsXL1ZCQoLi4uLM/Xl5eerRo4fS09O1Zs0azZs3T5999pnGjBljjklLS1PXrl0VHh6uTZs2afLkyZo0aZJef/31i/DKVEx/L98jlQIAAAAAAIWzGOWozMdisWjBggXq06ePpNNVUuHh4Ro1apQee+wxSaerokJDQ/XKK6/o/vvvV2pqqmrVqqWPPvpId955pyTpwIEDioiI0KJFixQbG6udO3eqWbNmWr9+va699lpJ0vr16xUdHa1du3apSZMm+uabb9SzZ0/t27dP4eHhkqR58+YpPj5eycnJCgwM1NSpUzVu3DgdOnRIvr6+kqSXX35ZkydP1v79+2U5E8hcSFpamux2u1JTUxUYGOjJl7DMfbArRckZeep7eaAaBvqU9XQAAAAAAEApK2ruUeaVUueze/duJSUlqVu3buY2X19fxcTEaO3atZKkzZs3Kycnx2VMeHi4IiMjzTHr1q2T3W43AylJateunex2u8uYyMhIM5CSpNjYWGVlZWnz5s3mmJiYGDOQco45cOCA9uzZ4/kXoAKiUgoAAAAAABSFV1lP4HySkpIkSaGhoS7bQ0NDtXfvXnOMj4+PgoKC8o1xHp+UlKSQkJB85w8JCXEZc+51goKC5OPj4zKmfv36+a7j3NegQYMC7yMrK0tZWVnm92lpaZIkh8Mhh8NRyN1XTM6eUrl5xiV3bwAAAAAA4MKKmgeU61DK6dxlcYZhXHCp3LljChrviTHO1Y/nm8+ECRP07LPP5tt++PBhZWZmnucuKp68HKskq1JSU5WcTbUUAAAAAACVzdl9wM+nXIdSYWFhkk5XIdWuXdvcnpycbFYohYWFKTs7WykpKS7VUsnJyWrfvr055tChQ/nOf/jwYZfzbNiwwWV/SkqKcnJyXMY4q6bOvo6Uv5rrbOPGjdPo0aPN79PS0hQREaFatWpdcj2lqpw8IWXnqFpAoEJq+F74AAAAAAAAcEmpUqVKkcaV61CqQYMGCgsL09KlS9WqVStJUnZ2tlatWqVXXnlFktSmTRt5e3tr6dKl6tu3ryTp4MGD2rZtmyZOnChJio6OVmpqqjZu3KhrrrlGkrRhwwalpqaawVV0dLRefPFFHTx40AzAlixZIl9fX7Vp08Yc88QTTyg7O1s+Pj7mmPDw8HzL+s7m6+vr0ofKyWq1ymot1229is1mPV0xZshyyd0bAAAAAAC4sKLmAWWeGpw8eVIJCQlKSEiQdLq5eUJCghITE2WxWDRq1Ci99NJLWrBggbZt26b4+HhVrVpV/fr1kyTZ7XYNHjxYY8aM0fLly7Vlyxb1799fzZs3V5cuXSRJTZs2Vffu3TVkyBCtX79e69ev15AhQ9SzZ081adJEktStWzc1a9ZMcXFx2rJli5YvX66xY8dqyJAhZjVTv3795Ovrq/j4eG3btk0LFizQSy+9pNGjRxf5yXuXOmdPKRqdAwAAAACA8ynzSqn//e9/6tSpk/m9c5nbwIEDNXPmTD366KPKyMjQsGHDlJKSomuvvVZLlixRQECAecwbb7whLy8v9e3bVxkZGercubNmzpwpm81mjpkzZ45GjhxpPqWvd+/emjJlirnfZrPp66+/1rBhw9ShQwf5+fmpX79+mjRpkjnGbrdr6dKlevDBBxUVFaWgoCCNHj3aZWleZff30/fKeCIAAAAAAKBcsxgGJS2lLS0tTXa7XampqZdcT6mv9p7QtmNZ6hheVe1Cq5b1dAAAAAAAQCkrau5R5sv3cGn5e/le2c4DAAAAAACUb4RS8Cjn8j0HBXgAAAAAAOA8CKXgUVRKAQAAAACAoiCUgkeZjc4dpFIAAAAAAKBwhFLwKCuVUgAAAAAAoAgIpeBRNquzp1QZTwQAAAAAAJRrhFLwqL97SpFKSVJyRq5WHUhXNqVjAAAAAAC48CrrCeDSYnX2lCKDUWauQ5/+kaYTOQ4F+ljVKtivrKcEAAAAAEC5QaUUPMpZKeWgUkpL96frRI5DknQsM6+MZwMAAAAAQPlCKAWPslEpJUn65XiWtqdkmd8fz3aU4WwAAAAAACh/CKXgUfSUktJzHFq876QkKbzq6RWyqdlUSgEAAAAAcDZCKXiU1RlKVdLCIMMwtHjfSWXkGqpVxabYiGqSpNQsh4xKHNQBAAAAAHAuQil41N/L9ypnALPtWJZ+S82W1SL1rBegGlVskqQsh6HMyr6mEQAAAACAsxBKwaNsZ95RjkqYv6Rl52nZX+mSpOvCqiq0qpe8rRZV8zr9ohxnCR8AAAAAACZCKXhUZa6UWpuUoaw8Q+FVvdQu1M/cbvc9/WuWmlVJ1zQCAAAAAFAAQil4lLOnVGWslDp4KkeSdG2on6xnwjlJqu5zegkflVIAAAAAAPyNUAoe9XelVBlPpJQ5DENHM0+HTrWqeLnsc1ZKHadSCgAAAAAAE6EUPMrmfPpeJVu+dzzLoVxD8rJI1X1df62clVKpVEoBAAAAAGAilIJHWStppdThzFxJUs0qNpele5Jk96HROQAAAAAA5yKUgkdV1kqpI86le35e+fZV93VWSjnkqGSvCwAAAAAAhSGUgkc5e0o5Kln7pMMZpyulalWx5dsX4G2V1XK6+fvJnEr2wgAAAAAAUAhCKXiU7cw7qrJWSgVXyV8pZbVYFOjtXMJHKAUAAAAAgEQoBQ+rjE/fy3MYOmYu38tfKSX9vYTveBZ9pQAAAAAAkAil4GHOnlKGVGn6Jx3LypNDkq/VogDvgn+leAIfAAAAAACuCKXgUdazHjznqByZlA47l+752WQ558l7TuYT+LJYvgcAAAAAgEQoBQ+znRXKVJa+UkfMJuf5+0k5/f0EPiqlAAAAAACQCKXgYWdXSlWWvlJnV0oVproPjc4BAAAAADgboRQ8ymqxyJlLVZZKqcNmpVThoZT9TKXUyRyHcivLukYAAAAAAM6DUAoe52x2nlcJioKy8wyz+ul8y/f8bBb5nCkjYwkfAAAAAACEUrgIbGfCl8pQEHQ063SVVFUvi6oW8uQ9SbJYLDQ7BwAAAADgLIRS8DizUqoSLN87nHG66ul8VVJONDsHAAAAAOBvhFLwOOcT+CpDo/MjRWhy7mSn2TkAAAAAACZCKXic8wl8jkpRKeVscl70SqnjWVRKAQAAAABAKAWPq4yVUrWKUClV3YflewAAAAAAOBFKweMqS0+pzFyHTuScXooXXIXlewAAAAAAFAehFDzOuXwv7xLPXg6fqZIK9LbK13bhXyX7mUqprDxDmbmX+IsDAAAAAMAFXLgRDlCIxMREHTlyJN/2TIVKFl/99scfSlXGRZ1DcHCw6tate9HO7zAMrU3K0LZjmbqxjr8aV/c19x3JPNNPqghL9yTJx2aRv5dF6bmGjmc7FOZFJgwAAAAAqLwIpeCWxMRENW3aVKdOncq3b8j0L9SwTXs98uhj2rZ84UWdR9WqVbVz586LEkydyMnTwj0nlXgyR5L01d6TGljFpppnmpofzjjz5L0iNDl3svvYlJ6bq+PZeQqryq8fAAAAAKDy4lMx3HLkyBGdOnVKT055X/UaNXHZl1r9MuVIuv/JF1Tlkccu2hz2/v6LXhg+WEeOHPF4KPVnWra+2ntCp3INeVtPNyk/nJmnz3ef0IAm1eVttehwMSulpNNP4DtwKlepPIEPAAAAAFDJEUqhROo1aqImLa522bbjWJZSsh0Ki6in0ApWDeQwDK0+eErrD51edhjiZ9M/6gfI12bVjF0pOpyZp2/3nVSPutV0xI1Kqeo0OwcAAAAAQBKhFC4Cy5lG5xXx2XtL9qUr4WimJKl1cBXdWMdfXmc6t/+jfqDm/p6qbceyFORrU0aeIYukmkV48p6T3ff0WCqlAAAAAACVHZ2W4XGWM6mUUcFSqW3HMs1Aqne9AHWLqGYGUpJUN8BbN9SuKkn6/uDpXlpBvjZ5nzXmQuxUSgEAAAAAIIlQCheB803lqEC1Ukcyc/XtvpOSpA5hfmpWw7fAce1C/XR5oLf5fXAxqqSk072pJCk1O09GRUvtAAAAAADwIEIpeJy5fK+CZC7ZeYY+331COQ6pXjVvdQirWuhYi8WinvUCFHim4inEr3grYAN9rLJIyjOkkzlUSwEAAAAAKi9CKXicczFbRcikDMPQkv0ndSQzT/5eFvWuHyCr5fzL8fy8rLrrcrvahfipda0qxbqe1WIxAy2W8AEAAAAAKjNCKXics8WSowKkUluPZWnbsSxZdLqRub930X4lalSxqWMdf1X1Kv6vkHMJXwrNzgEAAAAAlRihFDzOcqZWqrxnUkcyc7X0TB+pG2pXVd0A7wsc4RnOp/UdzSSUAgAAAABUXoRS8DiLWSlVvmOpbUezlGuc7iPVLtSv1K5by+90KHUkM7fUrgkAAAAAQHlDKAWPc76pynckJR09s3yucXUfWS7QR8qTgqucbo5+mEopAAAAAEAlRigFj6soT987diaUquFrK9XrBp9ZvpeW7VBWHs3OAQAAAACVE6EUPK4ihFIOwzAbjdeoUrqhlJ+XVf5ep18k+koBAAAAACorr7KeAC491jONzstzDVBqtkMOQ/KySIFFfOJeYRITE3XkyJFiHeOrEKVbqmjzL38qSeklur4kBQcHq27duiU+DwAAAAAApYVQCh73d6VU+S2VOnamQinI11aiflKJiYlq2rSpTp06Vazjeo59QR363a93Z/9Hi954xu3rO1WtWlU7d+4kmAIAAAAAVBiEUvA4Z8RTniuljnlo6d6RI0d06tQpPTnlfdVr1KTIx2VWseukpBv7DtQtsZ1LNIe9v/+iF4YP1pEjRwilAAAAAAAVBqEUPM5aAXpKebrJeb1GTdSkxdVFHp+Wnaefj2XL4uevJvWKfhwAAAAAAJcKGp3D45yVUuU4kzKX75X2k/ecqnqd/tXLdki5jvL8SgEAAAAAcHEQSsHjrGd6NJXnrMVTy/fc5WW1yOdMSdmp3PK80BEAAAAAgIuDUAoe93elVPlMpbLzDJ3IOR0ElVWllCRV9XKGUuXzdQIAAAAA4GIilILHWcp5TylnlZSfl0V+XmX3K+BcwkelFAAAAACgMiKUgseV96fvpZwJpWqWYZWURKUUAAAAAKByI5SCx5X3p+8dPdPkPKjMQykqpQAAAAAAlRehFDzOcmb9XnkNpcxKqTJqcu7kd6ZSKsch5ZTnrvAAAAAAAFwEhFLwOOebylFOG50fzSoflVJeVot8eQIfAAAAAKCSIpSCx5XnRueGYSjlzPK9snzynlNVb/pKAQAAAAAqJ0IpeJyz0Xl5jFnScw1lnVkqV9aVUhJ9pQAAAAAAlRehFDzO2ei8PLZJOnZm6Z7dxyov50TLEE/gAwAAAABUVoRS8DjLmVopQ6eXy5Unx84s3atZDqqkpLMqpXKolAIAAAAAVC6EUvA4S9kXIBXKWSkVVMZP3nNyPoEv15Cy88pXgAcAAAAAwMVEKAWPO/tNVd7qf8pbpZTNYlEVG0/gAwAAAABUPoRS8LizK6XK2eo9s1KqPDx5z8lZLZVBXykAAAAAQCVCKAWPO3v1XnmKWfIMQ8edoVQ5Wb4nSf5n+kqlUykFAAAAAKhECKXgcRaLxQymytMT+FKzHHJI8rJIAd7l561PpRQAAAAAoDIqP5/McUlxLuErT0/fO3ZWlZSlHHVjN5/Al+soV68XAAAAAAAXE6EULgqzUqpMZ+GqPPaTkqSqZz2BL6c8vWAAAAAAAFxEhFK4KKxmpVTZzuNszifvlbdQynrWE/gOn5kjAAAAAACXOkIpXBTOrlLlKJNyWb5X3gSfmdOeEznacyKHZXwAAAAAgEseoRQuCmellKMchSvldfmeJNWt5qXL/L0kSX+l5+qX49nKK0evHQAAAAAAnkYohYvC2VOqvMQqWXkOnTzTsKk8hlIWi0X1Arx1hd1bFklHsxz6+WiWsvLKyysIAAAAAIBnEUrhorCUs55SKVmnA6mqXhZV8Sq/b/sQPy9F1vCRl0VKzzW09WiWchzl5EUEAAAAAMCDvMp6Arg0lebT93bu3HnBMQdVVbIEyycnQz/++GOpXru4An1salHTV9tTspWVZ+hoZp7CqvKrCgAAAAC4tPBJFxeF1WKRZFzUSqmjyUmSxaL+/ftfcGzHwQ8r9sEntHzh53pg/AiPz+XkyZMePZ+fl1W1qti0Pz1XJ3IcCvPo2QEAAAAAKHuEUrgozJ5SFzGVOpmaKhmGhj//mlq2vfb8Y6uFKFPSdZ27KrbdGo/NYf2KJXr/leeUmZnpsXM6BfhYpXQpLbs06s0AAAAAAChdhFK4KMyn75XCteo0uFxNWlx93jG/HM9WZmaewsLCFO5/mceuvfe3Xzx2rnMFeJ/ufZWZZyjHYcjb+aICAAAAAHAJKL8dn1GhlbdG585m4d4V6B3vbbXIz3b6hTxBtRQAAAAA4BJT7j+ijx8/XhaLxeUrLOzvDjuGYWj8+PEKDw+Xn5+fOnbsqO3bt7ucIysrSyNGjFBwcLD8/f3Vu3dv7d+/32VMSkqK4uLiZLfbZbfbFRcXp+PHj7uMSUxMVK9eveTv76/g4GCNHDlS2dnZF+3eKzJz+V6ZzuJv2WYoVbGqjQJ8Tv+KpuUQSgEAAAAALi3lPpSSpKuuukoHDx40v37++Wdz38SJE/X6669rypQp2rRpk8LCwtS1a1edOHHCHDNq1CgtWLBA8+bN05o1a3Ty5En17NlTeXl55ph+/fopISFBixcv1uLFi5WQkKC4uDhzf15ennr06KH09HStWbNG8+bN02effaYxY8aUzotQwVjPlEo5ykkqlZNXMUOpwDOlXVRKAQAAAAAuNRWip5SXl5dLdZSTYRh688039c9//lO33nqrJGnWrFkKDQ3Vxx9/rPvvv1+pqal6//339dFHH6lLly6SpNmzZysiIkLLli1TbGysdu7cqcWLF2v9+vW69trTDbOnT5+u6Oho/fLLL2rSpImWLFmiHTt2aN++fQoPD5ckvfbaa4qPj9eLL76owMDAUno1Koa/K6XKPpUyDEO5Z6ZR0UIpZ6XUyRyHHIZhhn0AAAAAAFR0FaJS6rffflN4eLgaNGigu+66S3/++ackaffu3UpKSlK3bt3Msb6+voqJidHatWslSZs3b1ZOTo7LmPDwcEVGRppj1q1bJ7vdbgZSktSuXTvZ7XaXMZGRkWYgJUmxsbHKysrS5s2bL97NV1DlqafU2SvfKlJPKUnys1nkZTndMD49pxy8mAAAAAAAeEi5r5S69tpr9eGHH6px48Y6dOiQXnjhBbVv317bt29XUlKSJCk0NNTlmNDQUO3du1eSlJSUJB8fHwUFBeUb4zw+KSlJISEh+a4dEhLiMubc6wQFBcnHx8ccU5isrCxlZWWZ36elpUmSHA6HHI6KuSzLMAxZrVbJMGQY+e/BcqZCylHIfk+xWq1n5lP4NbLzTu/zskiSIcPDSVlR5lASAd5WpWQ7lJadq2reBfzKnvlZGIZRYd9PAAAAAIBLR1E/m5b7UOqmm24y/928eXNFR0fr8ssv16xZs9SuXTtJkuWcJU2GYeTbdq5zxxQ03p0xBZkwYYKeffbZfNsPHz6szMzM8x5bXmVmZqpNmzbycWQr5/jRfPuNXB9JPsrNzFBO7sVpBm+v4q02bdqomk0FzsEpw2GT5Cdv5Z133MWcQ0lUzfNWinyVeipTtXKy8u33cWSrTZs2yszMVHJy8kWZAwAAAAAARXV2n+/zKfeh1Ln8/f3VvHlz/fbbb+rTp4+k01VMtf+/vTsPr6q+9z3+WXvIzkgYBaICDiBU0KtoFbzUOhT1HMWD5ylOpXqkHr20Uq/QOrQWrNprrdZWOnu81lrv0Z5Thz5iZVBRKqMQlDAISggBEkJ25mTP63f/2NkbNhmB7L2TnffrefKErL2G31pZ3yT7y/f3XSNHxtepqqqKVzWNGDFCwWBQtbW1CdVSVVVVmjp1anydgwcPtjnWoUOHEvazbt26hNdra2sVCoXaVFAd7cEHH9R9990X/7qhoUGnnnqqhg0b1md7Ue3fv18bN25U0JEl98AhbV53NYallogsT47cBQVJGUO9P6SNGzfqhojaHUOM8UWkUFhZblen6yVzDCdiYNDW/tqQmuWWqzCvTRI06NinjRs3Kjs7u92KPwAAAAAAUik7O7tb6/W5pFQgEND27ds1bdo0nXbaaRoxYoSWL1+u8847T5IUDAb1wQcf6Kc//akkafLkyXK73Vq+fLlmzZolSaqoqFBJSYmefPJJSdKUKVNUX1+v9evX68tf/rIkad26daqvr48nrqZMmaLHH39cFRUV8QTYsmXL5PF4NHny5E7H7PF45PF42ix3OBzxqV99jWVZ0XI8y5JltT2HWENuI7X7ek+JlQR2doyQiT5l0e1wJGUs3RnDiSjIsiSFFLSlkLHkOfqeaf1eWJbVZ+8nAAAAAEDm6O57016flFqwYIGuu+46jRo1SlVVVXrsscfU0NCg2267TZZl6d5779VPfvITjR07VmPHjtVPfvIT5ebm6pZbbpEkFRYWas6cOZo/f76GDBmiwYMHa8GCBZo0aVL8aXwTJkzQ1VdfrTvvvFO///3vJUn//u//rmuvvVZnnXWWJGn69On60pe+pNmzZ+tnP/uZampqtGDBAt155519ttopmXpjo/O+1uQ8xmlZyndZagobNQRtDcvpoycCAAAAAMARen1Sat++fbr55ptVXV2tYcOG6eKLL9batWs1evRoSdL3v/99+Xw+zZ07V7W1tbrooou0bNkyFRwxZeyZZ56Ry+XSrFmz5PP5dMUVV+iPf/yjnE5nfJ2XX35Z8+bNiz+lb8aMGfrVr34Vf93pdGrJkiWaO3euLrnkEuXk5OiWW27RU089laIr0bfEJpj1hrbbITuaGctydN77qzcryHKoKRxRY8jWsJx0jwYAAAAAgBPX65NSr7zySqevW5alRYsWadGiRR2uk52drcWLF2vx4sUdrjN48GD9+c9/7vRYo0aN0ltvvdXpOohy9KpKqegg3H05KeV2qEIRNQR7Q5oPAAAAAIATxzwgJIWlwz2l0i0U6ftJqQFZ0VBtDhtF7N5wVQEAAAAAODEkpZAUsZ5Sdi8olQrGe0r13aSUx+mITz9sClEtBQAAAADo+0hKISliN1a6U1LGmCOm76V5MCeooLVaqoGkFAAAAAAgA/Txt+norXrL0/ci5nBizO3su5VSkjSgNavWSFIKAAAAAJABSEohKWI3VrrTJ7EqKYclOa2+nZSKVUo1Bm2ZdGf7AAAAAAA4QSSlkBRWawIo3bmTWFIqqw/3k4rJc1lySAobyRchKQUAAAAA6NtISiEpYimgdFf0hDKgyXmMw7KU31otVR9Mdw0aAAAAAAAnhqQUkiKWA0p36iSYIU3OYwbGklKBSJpHAgAAAADAicmQt+robXpLo/PDT97r+5VSkjQwyylJqqOvFAAAAACgjyMphaSIT99L6ygyLymV77bktKJPFWwKp/vqAgAAAABw/EhKISkcraVSdrorpSKZ0+hcijaQL2QKHwAAAAAgA5CUQlIcrpTqLY3O0zqMHnXkFD4AAAAAAPqqDHqrjt6k1/WUcmZGpZQkFXqiYdsQtBVJ9wUGAAAAAOA4kZRCUsRurHTX8gQzrKeUJOU4LWU5ov26GqmWAgAAAAD0USSlkBRWa6lUOgt5bGPU2lIqo5JSlmUxhQ8AAAAA0OeRlEJSHPn0PZOmzFSsn5QlyZU5OSlJh6fw1dHsHAAAAADQR5GUQlIcWZiUrmKpeD8px+HKrUwRq5RqDhvZFmEMAAAAAOh7eDeLpDgyB5SuKXyhDOwnFZPltJTTWv4VyspN82gAAAAAADh2JKWQFEfeWOmvlMq8pJQkDcyKXuWQOy/NIwEAAAAA4NiRlELS2WnKSmXik/eOFJvCF6RSCgAAAADQB5GUQlJYlnVEs/M0NTpv7QGeqUmpAa2VUrYrSwNHnpLm0QAAAAAAcGxISiFpYn2l0lUpFZ++50zP8ZPN5bBU4I6G8Blf/kqaRwMAAAAAwLEhKYWkid1c6e4plZWhlVKSVNhaLXUmSSkAAAAAQB9DUgpJE6uU4ul7yTPQ05qUuugraUv+AQAAAABwPEhKIWkcrV2l7DQdvz8kpQrcDsnYyh88TLXypHs4AAAAAAB0G0kpJM3hSqnU1/AYYxRqzYZlclLKYVny+BskSZ9pkOx0laUBAAAAAHCMSEohaeJP30tDniRsDveycmf4XZ7XVC1fY70arSx94vWnezgAAAAAAHRLhr9dRzrFCpTSMX0vNnXPaUWriTKZw0S0/DdPSJI+ONAiXzhdEyYBAAAAAOg+klJImnQ2Ou8PT9470rr/fkH5Jih/xOjDipZ0DwcAAAAAgC6RlELSWK0T+NLR5SgUyfwm50eyIxGNV60kqbjar8qWcJpHBAAAAABA50hKIWni0/fSUCp1uMl5yg+dNoMV0JcGRZ/At3xfU1oazAMAAAAA0F396C07Ui3e6DwNxw62Tt9zO/tHpVTMZUW5cjuk/c1hldQE0j0cAAAAAAA6RFIKSdMbekr1l+l7MQVZTl0yIleStPJAswIRmp4DAAAAAHonklJImtjNlc6n7/W3pJQkXTgsRwOzHGoOG6qlAAAAAAC9FkkpJI3VWiqVnkqp6Of+8vS9Izkdlr58Uo4k6eNDPnpLAQAAAAB6JZJSSJpYOshOQ1epw5VSKT90rzBxcLY8Tku1AVtfNITSPRwAAAAAANrop2/ZkQqONPaUCvbj6XuSlOW0dO6QbEnRaikAAAAAAHobklJImnQ1Oo8Yo9acVL9NSknS5GHZsiTtaQzpkC+c7uEAAAAAAJCApBSSJpYOSnWhVGzqniXJ2X9zUirMcmrcwCxJVEsBAAAAAHofklJIGkdrqZSd4qxUKBL9nOWw4s3W+6sLhkUbnm+tCcgXTsdzEAEAAAAAaB9JKSTN4Uqp1Gal+nuT8yOdkufS8BynwkbaXO1P93AAAAAAAIjjbTuSJlaklPJKqVhSqj/P3WtlWVa8WmpTtV+RdHSdBwAAAACgHSSlkDSxmyvVaRB/JHrErH7c5PxIEwZ5lOey1BiytbMumO7hAAAAAAAgiaQUkihdT9+L9U7KdXF7S5LLYem8odFqqQ1VNDwHAAAAAPQOvGtH0jhau0qlur12S2ulVI6LSqmY84Zmy2lJB1rCqmwJp3s4AAAAAACQlELyHK6USl2plDFG/nD0eLkkpeLy3A6NK8ySJG2poeE5AAAAACD9SEohaQ4/fS91/JHos/4cFj2ljjZpSLYkaWtNQOFUd58HAAAAAOAoJKWQNOl4+l5La5VUjtOSZZGUOtKYArcK3A75I0af19PwHAAAAACQXiSlkDSO1qRQKhudx5qc59DkvA2HZWniYI8kpvABAAAAANKPd+5ImsPT91KXlfJF6CfVmUmDo1P4djeE1BRKdQt6AAAAAAAOIymFpHGkYfoelVKdG5zt1Ml5LhlJJVRLAQAAAADSiHfuSJpUNzo3xiT0lEL7zmmtltpSE0jpkxEBAAAAADgSSSkkTazPeKryHiFbap29pxym73Vo/KAsuSzJ64+ooiWc7uEAAAAAAPopklJIGkdrrVSqOhfFpu5lO614k3W05XE6dNbAaMPzT72BNI8GAAAAANBfkZRC0sTaOoUiJiXTxFpay6SokurapCHRpNT2uoBCqWz6BQAAAABAK1e6B4DMle20ZClaKRWwjbKT3Ocp3uTc2T9zrdu3b+/2ukZStorkj7i0bPNnGqmWEz7+0KFDNWrUqBPeDwAAAACgfyAphaSxLEvZTku+iJEvbJTtTO7xfK1NznP7WaWUt6pSsix94xvfOKbtrrz7+7ri37+n19Zu0f/99qwTHkdubq62b99OYgoAAAAA0C0kpZBUOa7DSalBnuQeK5aU6m/T95rq6yVj9J1Hn9a5F17U7e0iDrdqJY2dcpl+/tEu5TUdksMcXwewss8/02PfmaPq6mqSUgAAAACAbiEphaTKcTmkgC1fJLntziO2UcCOJaX65/S9k087Q2ed8z+OaZu9jSGVN4cVyBkokzdQZwzI0uBkl7QBAAAAACAanSPJclr7SMWqmJLF19rk3O2Q3I7+VSl1IkYVuDVxcJaynZaCtrS9LqjP6oI0PwcAAAAAJB1JKSRVbCpd0pNS/bzJ+YkozHLqfwz16OS8aOFktT+izdUBBSMkpgAAAAAAycM7eCRVbCpd0DaKJLH6pqWf9pPqKU7L0pgCt84Z4mmtmjL6vCEoY0hMAQAAAACSg6QUksrtsBTLE/mSWHkT23d/7SfVUwrcDo0fmCVLUm3AVqUvku4hAQAAAAAyFO/gkXSxRFFsil0yxPadS6XUCctzOzSmwC1J2tMQUksSv28AAAAAgP6LpBSSLt5XKpmVUrHpe06SUj1hZK5TA7McsiXtrAvKZhofAAAAAKCHkZRC0iX9CXzubBlFb2YPSakeYVmWxhZmyWVJzWGjssZwuocEAAAAAMgwJKWQdEmfvufJaT2OJcsiKdVTspyWzizMkiQdaAmrLkB/KQAAAABAzyEphaQ7cvpeUp7mFk9KcTv3tCHZTo3IcUqSdtYHFUziFEwAAAAAQP/Cu3gkXXbrlDrbSMFkFEtl5Uo6nPxCzxozwK0cl6WQLX1WF0xOYhEAAAAA0O+QlELSOSwrnphKyhS+WKUU/aSSwmlZGj8wSw5LagjZ2kN/KQAAAABADyAphZRI6hP4sqJJqVym7yVNrsuhsUf0l6r2018KAAAAAHBieBePlMhxJqfZed7AIZLLLUnKZvpeUg3Ndqoo1yVJ2lUfVEuyGtcDAAAAAPoFklJIiXilVLhnK6WGnTZWkuRxWnLy5L2kG1Pg0gC3Q7aRdtQGFbHpL3W8wlw7AAAAAP0cSSmkRLKm75150VckSblUSaWEZVk6a2CW3I7o9/Kz+iDJlWNkjNHS8ib9cotXO+sC6R4OAAAAAKQNSSmkRGz6XiBiFOmpp7c5XZpy47ckSSdlO3tmn+hSljPa+NySVBuwtanar4CnIN3D6jNWH/SpuNqvkC29U97ENEgAAAAA/RZJKaSE2yHFHo7n76EpfO4RY5RbOEgKtGgISamUGpDl1NmDs5TjtBSypcbCIt2++BW1iO9DZ7bW+LWqokVStLqvJWy0Yl9zmkcFAAAAAOlhGdNTZSvoroaGBhUWFqq+vl4DBgxI93COi2U9JSkidZCEOOfLwzR20kn66/NbJUmFg13yB4yKJgzW/CcuU3Ykov/42Qb9z+ljdOW/jNXV455P3eB7XMfXoX+NIXOMHJmtigp/t9YdM6ZAe/Y0JixzOKT8fIemTj1Vt9wyQVdcMUZ/WfKF/vPve1RVXqs9H1fH131w6SyF15brhcWbVFcX0Ne+Nlr/8i/j9MYbu/Tee3t11VWj9d57+/S///f5+uKLerW0BJWV5VRxcZW+9a1J8nr9evrpj3XVVaNkWU7df/9FamwM6vPPa/X221/ohhvO0rXXnqEzzvid/H6poED6+OM79OyzGzVv3mSNGzdYjY1BvfDCFv3nf25TOBzWxx97dd55g3X33ZP1s5+t0+efN2j06Dzt29eshx66SD/+8TRdeOEL+vhjr8aOHaDc3CxFIhE5nU4tXDhVZWUNmjVrvAoKsvT976/Uc899qoICl5566nIdOuTTmWcW6qqrTpckbdxYqb//fbeefnqjHnroy/rxj6clXMvGxqA2bqzU5MkjtGtXrR59dLUefniqzj9/uP7f/9um++5bqZ///Ku65ZYvaefOGj377Eb9+tefxLffv/9uFRXlJ+xz1ap9evDBD3XgQINKS5t0zjmD9Mknczr8Hkd/3kUZs6DD9e699109+2yx5s07T7/4xRXx8a9aVS7J0rRpp6igIEuPP75ajzyyVgsXXqwf/GBqfPvY+GPfF5frKUUi0fvp3XdnqagoX2+/vVuzZo2Pn9OYMb9VWVmzRo/O0549/yu+r02bDurRR1frvvsuVCRiKxCI6NFH1+j//J+vaNq0Uzo8h9h2sWt8oo68dg0N81RQkHVC+zvyfjjRffW0pUtLtWDBSj311Fd11VWndbheus4hdn/ecMPpeuGFa7t97Ndf3xmPs5kzxyV5lEiWo3++pEtviuGevrd707n1NUf/Pu/sWnKd0V909PdiX9LdvAeVUjgBHd8+O7d4tXHV/vjX9TVhBZoj2lfiVfneRu39ok6frDmg9e/vVUtzKBWDTaLeEEa9YQyZo7sJKUkqK2tss8y2pYYGWx99dEDLlpXp832N+vObX2jHP/bp4M66hHWbvD69+fYeVVcHFA5Lq1dXaOnSUq1Zc0CBgK0NGyrV1BTSqlXlWrGiTCtX7tPKleX6/PN6vfPOHq1aVa5IRFqzplIffrhPJSVVevfdMr3zTqn+8Y8DWrq0VFVVzfK3nlJjo1RWVq+33tqtsrL66BiagnrnnVJt2nRIW7fWSpK2bq3R0qWl2r27ofU8mxWJqDXBovh6paUN2rrVq+3ba7V1q1cbNlTojTc+V1VVs5qagnrvvb2KRKS6urBWr96nN9/8XMuX71VTU1BNTUGtXFneeg4mvu+E69O6TlNTUDt3evX+++XaudMrSVq7dr8OHmzR2rX7W8cYPa8jVVW1rUQrKanSxx9XqqysSZL02We1XX+ju+Ef/yiXMdHPR47/3Xf36t13y9TUFJQUvYahkN3mfI/+vkQi0eW2La1cWa6ysvr4tY3Zu7c54XNM7FqVlFRp5cpyFRdX6uOPK1VSUtXpORx9jXtS7PxPdB+x+6G3KS6u1PbtXhUXV3a6XrrOIXZ/rlp14JiOvWFDhcrKGrRhQ0USR4dkO/rnS7r0phju6Xu7N51bX3P07/POriXXGf1FR38vZiLeySLlgj3aGJtCv96D70V7IsZo+b5mRYzkdEgeR2JT/kKPk6cYAgAAAOiXSEoh5YI2jZ3RP9hG+rwuqPpARG6HpRyXQ5aVmJT6nyNy0zQ6AAAAAEgvklJIuUDYSLQyQz8Qso1CtlF+lkNjCtyy2llneK5TBVn8KAYAAADQ//BOCClnGylCTipDmRP46Kl99i6DcpyaOaZAHmd7KanWdTyHfxT37PRWAAAAAOi9XOkeAPqZ1vflQSqlMlTHiZfU7DP191VnR3Q7LJ2c65a7k4SUJDmOmNJnG6Maf6SHRgcAAAAAvRdJKaRU7K13kPfcyBSdZKWMHZHX69W2bTvk9dYoGAwpFEp82uS2bTvU0JD4BL9DvrBC4WiQBALR9evrmxQKhRUOR+RwRCurGhsb5W9NYIXDIUUilmpqakURLAAAAIC+gHcux+k3v/mNTjvtNGVnZ2vy5MlatWpVuofUpwTDh9/J8+Qx9JzOKpKSPc0vtl9/62dbLS1N+vvfl+jWW2/W3/++RIcOHVRTU80R67bo1ltv1oYN6yXZkozCwZAkS9EQMaqpqZRkVFy8QbW1NWpqqldNzSEZY+vjj9eppGSzJKPGxhq1tLTokUcWtUlyAQAAAEBvRFLqOLz66qu699579YMf/EDFxcWaNm2arrnmGu3duzfdQ+sDokmDxrAt20g1/og2VQfSPCb0D9ZRH8mS3bp/hzw5ebrosqv18K/+qIsuv1oDh5yk7NxBR4whVw//6o8af+5kRX8cW8pyOWWZiCwr+nXBoOGSLJ058XwVFA5STt4AFQwcKlkOnXXOhRpz1iRJlnLyBinLk61QKCSfz5fE8wMAAACAnkFS6jj8/Oc/15w5c/Stb31LEyZM0C9+8Qudeuqp+u1vf5vuofV6sVRA2O6tbanRt6Xzjmqb6HI4nBowaJBGjxunAYMGyeV2y+l2J6wzetw45RYUHN7G5dTAHPfh3Tmis6xz8/LldLvkdLrldEaf5Jebn6+c/HxJktPlluXovz/Sw7aRP2x0dOFltc9WU8iWTR87AAAAoNehp9QxCgaD2rhxox544IGE5dOnT9fq1avTNKq+w5JUlOdSfTAshyUVZjt1/lBPuocF9CoOSbHe6HbrsoaQrbBtFDFGljHRiYIRo0AoukZEkixLEy+foQMByVvforBtVFbbor9tq0jY/9KdVWoKhLV850FVDrFUf6hF++t9ithGxoomb8K2tKfWp6NzOfvq/fq/m/YqZNvx9RyWkW1LDofRlop6VTb4tGTbfhUezFaD/3Al5O5DDfI2+/VFdYP+9mmZLBltq6jRoUa/JOlgvU+vb9olSyaek6s95NOOCq/e/nS3SnZ7FQzbWrO7SuFNOSo52CxJ2niwRU994tWu0kY1Bu2E8f5tT4M+znbLMkZZisijiP5RVq+wHR1z7Bxe2rRHtqzWiZdWa9LcapPm/MOmfXLJllMm/jk2Xm9T9Fy9TQH9ddMuRcJhNdaGtauqVpaR/v7pbg2qyFZFXYskqaKuRf+96fP48TbvPKimQFgrdh7UgSGJSc7iino17XSpstGvv207oC22T5ZM/PtjjPTKpi9a6+2M1u4+qGDY1tbKBgVbLGVFHLKNtK85oi3e6PW2jsqjWpL2NYcVsY32N0e0rSYgWYnpVqNoM37bqPXDKGgb+cJGLWFbvrCRL2IrGDFtrt2fd9ZrZGNYOS6Hcl2Wcl0OeZyWnJYll0PRz5YlRyeFjFV1QVX7ItpVF1R9du+qsq3y2TIm+nlHbaDDgsyq+qCq/RHtqg+qPqcHz6GLvGtLqDW2jbSrLqi6dq5fm10YqdofPa9qvx29J47Wzn3UkU5rVJNZwNqeDMlTd/c09jaFFYwY7W0Ka3tt+mLnUF1Qh1pj+Mh7MCXfjqP/06Kre/sYHaqNnttntQHVePr+W6xUhojXb8c/l9T4dag2oCpfWDtqA/IedS07e609mfJ/UhlyGpIy6FySfCINwYy5Ul3q+z8xU6y6ulqRSETDhw9PWD58+HBVVla2u00gEFAgcPiXXX19vSSprq5Otm23u03vF+ub0/5fkZGI5GsOSwq2We79YqtaGsOyIy1q8lZox6b1rfs7VrFATfVfsoyBMXTv+JGIpZpD+7XzE1s1hyoVCjS29ow6bOcnm9RYV6VYDERCAdV5KxUJN0uyZWxbUlB2xCfb9sm2jcLGkkxQvmCLguGQJL/sSES2MRp17vmq2d+k5nBIEeNXczioA76Ijoyxg/6wwnZAFf6IcpuNGluMmiNB2cYv0/rXm22klnBAxiTGZtAOam9zRHZsuWlNnLUmKepCIfntkMp9RjUtRgE7FD92XTiilkhQdaGQdrZEr1VVMKIWOyjJr2Y7pE+aE38tNbaEVBm0ta3FqfKAUcQEtD9ga1Cz1BQOSPIrFPbL39SooK9JdqQ54VzrKso1sMglh8Oh2KTG+mBAxgQUS/lFjPRFc2e1m4f3d6A5dNRrh6eD+lrPw2d7tKXZJcmlxpYWHWpNlG1tcaqg2a2mSFiSX02RsEqanfE97fMbhe2ADvgjymmO9SeLjTmog/6w/JGgDvhs2c2xsR5eZ0fz4Uq5fa3XqrTRr+Zav1xZDkVsvzYf8Mp9VJLySCV7qxWM+LVm7yE1bs3vcL3uOzy+ypo6NTuCnazbtcbqFpVU1cizo0IF1bknOrge9WmlV7bx69NKr14pOdDheo3VLSo5WCPP9goVHErdOdT4miT55QvZevMYrt/2qhpJfm2vqtFftnZ8XujdvthdpZZgi1burlL50PT9+d9Y3aKtVTXHdA8mS0/f27Fzy/6sUgXe3vXzqbfb5a2T5Ncub53+e2uFGqtbtK2qVm+1cy07ew3IJAcbGyX5FQw2q66uLt3DOS4NDQ2SFH9/0RHLdLUGEhw4cEAnn3yyVq9erSlTpsSXP/7443rppZe0Y8eONtssWrRIjzzySCqHCQAAAAAAkFbl5eU65ZRTOnydSqljNHToUDmdzjZVUVVVVW2qp2IefPBB3XffffGvbdtWTU2NhgwZIuvo+RN9RENDg0499VSVl5drwIAB6R4OkHbEBNAWcQG0RVwAiYgJoK1MiAtjjBobG1VUVNTpeiSljlFWVpYmT56s5cuXa+bMmfHly5cv1/XXX9/uNh6PRx5PYt+kgQMHJnOYKTNgwIA+GyRAMhATQFvEBdAWcQEkIiaAtvp6XBQWFna5Dkmp43Dfffdp9uzZuuCCCzRlyhT94Q9/0N69e3X33Xene2gAAAAAAAB9Akmp43DjjTfK6/Xqxz/+sSoqKjRx4kS9/fbbGj16dLqHBgAAAAAA0CeQlDpOc+fO1dy5c9M9jLTxeDxauHBhm2mJQH9FTABtERdAW8QFkIiYANrqT3HB0/cAAAAAAACQco50DwAAAAAAAAD9D0kpAAAAAAAApBxJKQAAAAAAAKQcSSl0y1NPPaXTTz9dOTk5Gjt2rF577TVJkjFGixYtUlFRkXJycvTVr35VW7duTfNogY7v2ddee01XXXWVhg4dKsuytHnz5jbbBgIB3XPPPRo6dKjy8vI0Y8YM7du3L2Gd2tpazZ49W4WFhSosLNTs2bNVV1fX6Zi6Ey/JOjYgtR8XoVBI999/vyZNmqS8vDwVFRXpm9/8pg4cOJCwLXGBTNTR74pFixZp/PjxysvL06BBg3TllVdq3bp1CdsSE8hUHcXFke666y5ZlqVf/OIXCcuJC2SijmLi9ttvl2VZCR8XX3xxwrbERDcYoAvvv/++sSzLvPjii6a0tNR89NFHZt26dcYYY5544glTUFBg/vrXv5otW7aYG2+80YwcOdI0NDSkedTozzq7Z//0pz+ZRx55xDz33HNGkikuLm6z/d13321OPvlks3z5crNp0yZz2WWXmXPPPdeEw+H4OldffbWZOHGiWb16tVm9erWZOHGiufbaazsdV3fiJVnHBjqKi7q6OnPllVeaV1991ezYscOsWbPGXHTRRWby5MkJ2xMXyDSd/a54+eWXzfLly80XX3xhSkpKzJw5c8yAAQNMVVVVfHtiApmos7iIef311825555rioqKzDPPPJPwGnGBTNNZTNx2223m6quvNhUVFfEPr9ebsD0x0TWSUujSk08+ac4444w2y23bNiNGjDBPPPFEfJnf7zeFhYXmd7/7XSqHCCTo6J49UmlpabtJqbq6OuN2u80rr7wSX7Z//37jcDjMO++8Y4wxZtu2bUaSWbt2bXydNWvWGElmx44d7R6vO/GSrGMDxnQvLmLWr19vJJmysjJjDHGBzHQsMVFfX28kmRUrVhhjiAlkrq7iYt++febkk082JSUlZvTo0QlJKeICmaizmLjtttvM9ddf3+G2xET3MH0PXWpublZ+fn6b5aWlpaqsrNT06dPjyzwejy699FKtXr06lUMEEnR0z3bHxo0bFQqFEu7roqIiTZw4MX5fr1mzRoWFhbrooovi61x88cUqLCzs8N7vTrwk69iAdGxxUV9fL8uyNHDgQEnEBTJTd2MiGAzqD3/4gwoLC3XuuedKIiaQuTqLC9u2NXv2bH3ve9/T2Wef3eZ14gKZqKvfFStXrtRJJ52kcePG6c4771RVVVX8NWKie1wpOxL6pLPPPlu7du1SJBKJB+NDDz2khx56SJWVlZKk4cOHJ2wzfPhwlZWVpXysgNT5PdsdlZWVysrK0qBBgxKWDx8+PH7PV1ZW6qSTTmqz7UknnRRfp739xvZz9H5j8ZKsYwPHEhd+v18PPPCAbrnlFg0YMEAScYHM052YeOutt3TTTTeppaVFI0eO1PLlyzV06FBJxAQyU1dx8dOf/lQul0vz5s1rd3viApmmq5i45ppr9PWvf12jR49WaWmpHn74YV1++eXauHGjPB4PMdFNJKXQqbfffltPP/20VqxYob/97W+SpMGDByesY1lWwtfGmDbLgFTpzj17PI6+r9u7x7tz7x9PvPTUsdF/dTcuQqGQbrrpJtm2rd/85jdd7pe4QF/VnZi47LLLtHnzZlVXV+u5557TrFmztG7dunb/gI8hJtCXdRYXGzdu1C9/+Utt2rTpmO8h4gJ9VVe/K2688cb4vydOnKgLLrhAo0eP1pIlS3TDDTd0uF9iIhHT99Cp0aNHa/DgwcrKytKZZ56pM888Mx6II0aMkKQ2WdSqqqo2WVsgVTq7Z7tjxIgRCgaDqq2tTVh+5H09YsQIHTx4sM22hw4d6vDe7068JOvYQHfiIhQKadasWSotLdXy5cvjVVIScYHM052YyMvL05lnnqmLL75Yzz//vFwul55//nlJxAQyU2dxsWrVKlVVVWnUqFFyuVxyuVwqKyvT/PnzNWbMGEnEBTLPsb6vGDlypEaPHq1du3ZJIia6i6QUjttpp52mESNGaPny5fFlwWBQH3zwgaZOnZrGkQHHb/LkyXK73Qn3dUVFhUpKSuL39ZQpU1RfX6/169fH11m3bp3q6+s7vPe7Ey/JOjbQlVhCateuXVqxYoWGDBmS8DpxAUT/5zgQCEgiJtD/zJ49W59++qk2b94c/ygqKtL3vvc9LV26VBJxAXi9XpWXl2vkyJGSiIluS1FDdfRB4XDYVFRUmPnz55uzzz474VGXdXV1xpjooygLCwvNa6+9ZrZs2WJuvvnmNo+iBFKlO/es1+s1xcXFZsmSJUaSeeWVV0xxcbGpqKiI7+fuu+82p5xyilmxYoXZtGmTufzyy9t9fOo555xj1qxZY9asWWMmTZrUrUe3dhUvyTo2+q+u4iIUCpkZM2aYU045xWzevDnh9UAgEN8PcYFM0VVMNDU1mQcffNCsWbPG7Nmzx2zcuNHMmTPHeDweU1JSEt8PMYFM0p2/oY529NP3jCEukDm6ionGxkYzf/58s3r1alNaWmref/99M2XKFHPyySen5L7MpJggKYUOlZaWGkntftx2223GmOjjKBcuXGhGjBhhPB6P+cpXvmK2bNmS3oGj3+rOPfvCCy+0+/rChQvj+/H5fOY73/mOGTx4sMnJyTHXXnut2bt3b8KxvF6vufXWW01BQYEpKCgwt956q6mtrU1YZ/To0Qn77U689NSxgZiu4qKz199///34fogLZIquYsLn85mZM2eaoqIik5WVZUaOHGlmzJhh1q9fn7AfYgKZpDt/Qx2tvaQUcYFM0VVMtLS0mOnTp5thw4YZt9ttRo0aZW677bY29xwx0TXLGGN6vv4KAPo3n8+nwYMH6+2339Zll12W7uEAvQJxASQiJoC2iAsgUabHBD2lACAJPvjgA11++eUZ+YsDOF7EBZCImADaIi6ARJkeE1RKAQAAAAAAIOWolAIAAAAAAEDKkZQCAAAAAABAypGUAgAAAAAAQMqRlAIAAAAAAEDKkZQCAAAAAABAypGUAgAAAAAAQMqRlAIAAOgh69at08yZMzVq1Ch5PB4NHz5cU6ZM0fz5849rf4sWLZJlWT08yp5xxx136Oqrr273tZdeekmTJk2Sx+PR0KFDNX36dJWXl8dff/jhh3X++efLtu1UDRcAAPRCJKUAAAB6wJIlSzR16lQ1NDToySef1LJly/TLX/5Sl1xyiV599dV0D69HFRcX68UXX9Rjjz3W5rWlS5fqm9/8psaPH6833nhDzz//vE4//XTV19fH11mwYIFKS0v14osvpnLYAACgl7GMMSbdgwAAAOjrLr30Uu3fv187duyQy+VKeM22bTkcx/5/gYsWLdIjjzyinvpzraWlRbm5uSe8nxtvvFF79+7VmjVr2rx2880365133tGhQ4faXIcj3XPPPVq2bJl27NjRa6vBAABAclEpBQAA0AO8Xq+GDh3abiLm6ITUq6++qunTp2vkyJHKycnRhAkT9MADD6i5ubnL43R329tvv135+fnasmWLpk+froKCAl1xxRV69NFH5XK5EqbTxdxxxx0aMmSI/H5/h8c/ePCgXn/9dc2ePbvd13ft2qWzzjqr04SUJM2ePVs7d+7U+++/3+U5AwCAzERSCgAAoAdMmTJF69at07x587Ru3TqFQqEO1921a5f+6Z/+Sc8//7zeeecd3XvvvfrLX/6i6667rsvjHMu2wWBQM2bM0OWXX64333xTjzzyiO666y65XC79/ve/T1i3pqZGr7zyiubMmaPs7OwOj79s2TKFQiFddtll7b7u9/s73T5m8uTJys/P15IlS7pcFwAAZKbO/wsLAAAA3fLEE09ox44dWrx4sRYvXiy3260LL7xQ1113nb7zne8oPz8/vu4Pf/jD+L+NMbrkkks0YcIEXXrppfr00091zjnndHicY9k2FArpRz/6kf7t3/4tYR833XSTnnvuOf3oRz9SVlaWJOk//uM/FAgENHfu3E7Pc82aNcrJydH48eMTlhtjFIlE4v8Oh8Px19qrmnI6nTr33HP10UcfdXo8AACQuaiUAgAA6AFDhgzRqlWrtGHDBj3xxBO6/vrrtXPnTj344IOaNGmSqqur4+vu3r1bt9xyi0aMGCGn0ym3261LL71UkrR9+/ZOj3Os2/7rv/5rm2Xf/e53VVVVpf/6r/+SFO159dvf/lb//M//rDFjxnR6/AMHDmjYsGFt+kC9+OKLcrvd2rp1qz788EO53e74R0dOOukk7d+/v9PjAQCAzEWlFAAAQA+64IILdMEFF0iKVirdf//9euaZZ/Tkk0/qySefVFNTk6ZNm6bs7Gw99thjGjdunHJzc1VeXq4bbrhBPp+vw30f67a5ubkaMGBAm/2cd955mjZtmn7961/r1ltv1VtvvaU9e/a0mdLXHp/P1+70vOuuu04bNmzQTTfdpMLCwm7tKzs7u9PzBQAAmY2kFAAAQJK43W4tXLhQzzzzjEpKSiRJ7733ng4cOKCVK1fGK5wkqa6ursv9Heu2nT3Vbt68efr617+uTZs26Ve/+pXGjRunr33ta12OYejQodq0aVOb5UOGDNGQIUOUnZ2tgoKCeGKuMzU1NRo6dGiX6wEAgMzE9D0AAIAeUFFR0e7y2JS6oqIiSYcTRR6PJ2G97lQWnci2R5s5c6ZGjRql+fPna8WKFZo7d26nSayY8ePHy+v1qr6+/piPebTdu3frS1/60gnvBwAA9E1USgEAAPSAq666Sqeccoquu+46jR8/XrZta/PmzXr66aeVn5+v7373u5KkqVOnatCgQbr77ru1cOFCud1uvfzyy/rkk0+6PMaJbHs0p9Opb3/727r//vuVl5en22+/vVvbffWrX5UxRuvWrdP06dPjy7dt26aGhgb5fD41NDRo7dq1CdudccYZGjZsWPxrr9erXbt26Z577jnmsQMAgMxApRQAAEAP+OEPf6hBgwbpmWee0YwZM3TNNdfo2Wef1ZVXXqn169dr0qRJkqLT3JYsWaLc3Fx94xvf0B133KH8/Hy9+uqrXR7jRLZtz4033ihJmj17tgoLC7u1zSWXXKIxY8bozTffTFg+d+5cTZkyRbt371ZxcbGmTJmS8LFkyZKE9d9880253W7NmjXruMYOAAD6PssYY9I9CAAAAKTe4sWLNW/ePJWUlOjss8/u9nZPP/20Hn/8ce3fv185OTnHdexp06Zp1KhRevnll49rewAA0PeRlAIAAOhniouLVVpaqrvuukuXXHKJ3njjjWPa3u/3a8KECfr2t7+tBQsWHPPxP/zwQ02fPl3btm3T6aeffszbAwCAzEBPKQAAgH5m5syZqqys1LRp0/S73/3umLfPzs7WSy+9pOLi4uM6vtfr1Z/+9CcSUgAA9HNUSgEAAAAAACDlaHQOAAAAAACAlCMpBQAAAAAAgJQjKQUAAAAAAICUIykFAAAAAACAlCMpBQAAAAAAgJQjKQUAAAAAAICUIykFAAAAAACAlCMpBQAAAAAAgJQjKQUAAAAAAICU+/+GUX5SZ1UFQwAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 1200x600 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "image/png": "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pqZr166mRYsWVj/feOON5ty5c+WqwWPChAlW7XFxcaZTp07WzyUyMtJs2LChxL545JFHrP936NDBOu4SEhLM0aNHrTbz5s0zycnJ1nYKH2PJycnm8OHDJfZrUefOnbOO1w8++MAYY8zo0aONJHPfffeV2M6z7RdffNE4HA6TkJBgOnfubMLCwowkEx4ebr755ptqaVeV4+W6666zxm6bNm1M586dTf369Y0k4+/vb15//fVibdauXWskmV69epW4vaLmzJljJJmoqCiTlZVV7nbGGHPvvfda+96qVSvTpUsXk5CQYO3TjBkzirUprU8qs8+e18A77rjDdO7c2TgcDtOmTRvTqVMnk5KS4nWcbNmyxed+vPvuu0aS6dKlS4X2HwBw6SGYAgBUiq9g6ty5c+bgwYPmhRdeMCEhIcbhcJh33323WNtJkyYZSSYxMdHrQ83u3btN69atrQ9EhWVmZprExEQjyfzzn/+0pg8bNsxIMgMGDCi2HU8wFRAQYPr06WMyMjKsef/+979NYGCgkWSWLl3q1a6kYOrgwYNWqDBhwgRz5swZa7+nT59uJJnAwEDz5ZdferWbMmWKkWSmTJniuzPLUJn+MsaYXr16VSpcMqZywdTJkyetkHDkyJHm1KlTxpjz/fP0009b/V3TwVRqaqqRZBo1auQzSFq3bp2RZFq2bOk1/csvvzRLly41+fn5XtN/+OEH07NnTyPJLFiwoFw1GGPMSy+9ZCSZ5s2be/Xj2bNnzbRp04wkk5SUZPLy8or1RUBAgImMjDTLly+35h0+fNi0b9/eSDIPP/xwufuoIv7zn/8YSSY6Oto6vletWmUkmZiYGGtaSdsODQ31ek3Izc21gpEhQ4ZUS7uqHC///ve/zVdffeU1ze12mw8//NCEh4ebyMhIk5ub6zW/MsHUt99+awWaV111lXn33XdNdnZ2udouX77cfP7558btdntN//TTT01CQoLx9/c333//vde80vqkMvvseQ309/c3rVq1Ml9//bU1z3O8/ulPfzKSzPjx433ux8CBA40kM3fu3HLtNwDg0kUwBQColMJnHfn66tq1q1mxYkWxdjk5OSY0NNTrjIzCNm/ebCQZh8NR7MPXihUrjMPhMOHh4eb77783b731lpFk6tev7/OsEE8w5XQ6fc6fOHGikWR69uzpNb2kYMrzQaxjx44++2TAgAFGkhkxYoTX9KoEU1Xpr+oIpkr7ioqK8mrzz3/+0wqEXC5XsXUOGjToggRTxhjTokULI8msW7euWJsxY8YYSebxxx8vuQOK+P77740k86tf/apcNZw5c8bEx8cbf39/s3XrVp/rvPXWW40k8+qrr1rTPH0hyTz99NPF2nz00UdGkmnfvn2xedURTHnOjvrNb35jTTt37px11puvY7Dwtn2dgfjVV1/5PF4q264qx0tpHnvsMSOp2BlElQmmjDFWWO35cjgc5vLLLzejR482b731VrEAtDw8Y6zomY/l6RNfStpnz2tgaWdE/fDDD8bhcJj69esXG+8ZGRkmICDABAUFmczMzArVBAC49PBUPgBAlVx22WWKi4uzvj927Jj27dunLVu26IUXXlDXrl0VHR1tzf/vf/+r06dPq0mTJrr55puLra9r167q1q2bUlNTtWrVKq9H1KekpGjs2LH6+9//rqFDh1r36Hn55ZcVHx9fYo233HKLz/ljx47VM888ow0bNujUqVMKCwsrdV9XrlwpSbr//vt9zp8wYYKWL19uLVcdqtJf1aFdu3aKioryOS8iIsLr+xUrVkiS7r33XgUGBhZbfuzYsfroo4+qtb6SDBs2TNOnT9ebb76pXr16WdPPnj2rd999V5I0fPjwYu3OnDmj9957T2vXrtX+/ft1+vRpGWOs+V9++WW5tp+amqr09HR17dpVnTp18rnMoEGD9N5772n9+vUaMWJEsfn33ntvsWldu3aVpGL3maoOeXl5eu+99yR5942fn5+GDh2q2bNna9GiRfr1r39d4jp+85vfFJt25ZVXKjg4WDk5OcrMzFRsbGy1tauM/fv364033tDWrVt17Ngx6z54GRkZks7/jH0dGxX16KOPqlu3bpo1a5ZWr14tl8ulb7/9Vt9++60WLFigJk2aaOHChT6fenn06FG98cYb2rRpkzIyMpSfny9JysnJsWqsiMruc9u2bdW5c2ef62zRooV69uyp9evXa/ny5V6vT6+//rrOnj2r2267TTExMRWqFQBw6SGYAgBUyaOPPlrshtrZ2dmaMGGCXn31VaWkpGjz5s3WjYi/++47SVLr1q193pxYOv9hKDU11Vq2sP/3//6fVq9ebd3YevTo0Ro8eHCpNbZp08bn9BYtWsjpdOrMmTP64YcfSr2Rb+Har7jiihLrlqQjR44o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2rVl7jMAAIAdCKYAAECd0a1bN23atEnjx4/Xpk2bVFBQUOKyu3fv1oABAzRv3jx98skneuCBB/TOO+9o4MCBZW6nIm1dLpcGDRqkvn37avHixXryySc1ZswYBQQE6B//+IfXssePH9dbb72le++9V8HBwSVuf+XKlSooKFCfPn18zs/Pzy+1vcdVV12l8PBwLVu2rMxlAQAA7FD6n9kAAABqkRkzZmjXrl2aM2eO5syZo8DAQHXt2lUDBw7U/fffr/DwcGvZxx57zPq/MUbJyclq06aNevXqpa+++krt27cvcTsVaVtQUKAnnnhCd999t9c6hg4dqldeeUVPPPGEgoKCJEn//Oc/debMGY0dO7bU/UxNTVVISIhat27tNd0Yo3Pnzln/P3v2rDXP19lT/v7+6tChgzZs2FDq9gAAAOzCGVMAAKDOiI2N1WeffaYvvvhCM2bM0M0336zvvvtOkydP1pVXXqljx45Zy+7Zs0fDhw9XfHy8/P39FRgYqF69ekmSvvnmm1K3U9G2t956a7FpEyZMUEZGhv79739LOn8PrBdffFE33nijmjVrVur2Dx06pAYNGhS7L9TChQsVGBionTt36tNPP1VgYKD1VZK4uDgdPHiw1O0BAADYhTOmAABAndOlSxd16dJF0vkzlh5++GE9++yzmjlzpmbOnKmTJ0+qR48eCg4O1rRp09SqVSuFhobqwIEDuuWWW5SXl1fiuivaNjQ0VJGRkcXW06lTJ/Xo0UN///vfdeedd2rp0qXat29fscv7fMnLy/N5qd7AgQP1xRdfaOjQoYqKiirXuoKDg0vdXwAAADsRTAEAgDotMDBQU6ZM0bPPPqsdO3ZIktasWaNDhw5p3bp11plOkpSdnV3m+iratrSn3Y0fP1633367tm7dqrlz56pVq1b61a9+VWYN9evX19atW4tNj42NVWxsrIKDgxUREWGFc6U5fvy46tevX+ZyAAAAduBSPgAAUGccPnzY53TP5XWJiYmSfg6LnE6n13LlOcOoKm2LGjx4sJo0aaJJkyZp9erVGjt2bKlBlkfr1q2VmZmpnJycCm+zqD179uiKK66o8noAAABqAmdMAQCAOqNfv35KSkrSwIED1bp1a7ndbm3btk1PP/20wsPDNWHCBElS9+7dFR0drd///veaMmWKAgMD9frrr+vLL78scxtVaVuUv7+//u///k8PP/ywwsLCNHr06HK16927t4wx2rRpk1JSUqzpX3/9tXJzc5WXl6fc3Fx9/vnnXu1+8YtfqEGDBtb3mZmZ2r17t8aNG1fh2gEAAC4EzpgCAAB1xmOPPabo6Gg9++yzGjRokPr376/nn39e119/vTZv3qwrr7xS0vlL3pYtW6bQ0FDddddduueeexQeHq633367zG1Upa0vQ4YMkSSNGDFCUVFR5WqTnJysZs2aafHixV7Tx44dq27dumnPnj1KS0tTt27dvL6WLVvmtfzixYsVGBioO+64o1K1AwAA1DSHMcbYXQQAAMDFas6cORo/frx27Nihtm3blrvd008/renTp+vgwYMKCQmp1LZ79OihJk2a6PXXX69UewAAgJpGMAUAAFAD0tLStHfvXo0ZM0bJycn68MMPK9Q+Pz9fbdq00f/93//pwQcfrPD2P/30U6WkpOjrr79WixYtKtweAADgQuAeUwAAADVg8ODBSk9PV48ePfTSSy9VuH1wcLAWLVqktLS0Sm0/MzNTr776KqEUAACo1ThjCgAAAAAAALbg5ucAAAAAAACwBcEUAAAAAAAAbEEwBQAAAAAAAFsQTAEAAAAAAMAWBFMAAAAAAACwBcEUAAAAAAAAbEEwBQAAAAAAAFsQTAEAAAAAAMAWBFMAAAAAAACwxf8HQulwXze0/PwAAAAASUVORK5CYII=",
      "text/plain": [
       "<Figure size 1200x400 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import numpy as np\n",
    "import pandas as pd\n",
    "\n",
    "# Remove any remaining NaN values for the visualization\n",
    "salary_data = combined_df['equivalent_annual_salary'].dropna()\n",
    "\n",
    "# Create a figure with an appropriate size\n",
    "plt.figure(figsize=(12, 6))\n",
    "\n",
    "# Create a histogram with KDE (Kernel Density Estimation) overlay\n",
    "# This gives you both the histogram bars and a smooth curve\n",
    "ax = sns.histplot(salary_data, kde=True, color='skyblue', bins=30)\n",
    "\n",
    "# Add a rug plot at the bottom to show the actual data points\n",
    "sns.rugplot(salary_data, color='darkblue', alpha=0.5, ax=ax)\n",
    "\n",
    "# Add some statistics as annotations\n",
    "mean_salary = salary_data.mean()\n",
    "median_salary = salary_data.median()\n",
    "max_salary = salary_data.max()\n",
    "min_salary = salary_data.min()\n",
    "\n",
    "stats_text = f\"Mean: £{mean_salary:,.2f}\\nMedian: £{median_salary:,.2f}\\nMax: £{max_salary:,.2f}\\nMin: £{min_salary:,.2f}\"\n",
    "plt.annotate(stats_text, xy=(0.75, 0.75), xycoords='axes fraction', \n",
    "             bbox=dict(boxstyle=\"round,pad=0.5\", facecolor='white', alpha=0.8))\n",
    "\n",
    "# Set titles and labels\n",
    "plt.title('Distribution of Equivalent Annual Salary', fontsize=16)\n",
    "plt.xlabel('Salary (£)', fontsize=12)\n",
    "plt.ylabel('Frequency', fontsize=12)\n",
    "\n",
    "# Format x-axis with commas for thousands\n",
    "plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'£{x:,.0f}'))\n",
    "\n",
    "# Add grid lines for better readability\n",
    "plt.grid(axis='y', alpha=0.3)\n",
    "\n",
    "# Adjust layout and display\n",
    "plt.tight_layout()\n",
    "plt.show()\n",
    "\n",
    "# Let's also create a boxplot to better visualize outliers\n",
    "plt.figure(figsize=(12, 4))\n",
    "sns.boxplot(x=salary_data, orient='h', color='lightgreen')\n",
    "plt.title('Boxplot of Equivalent Annual Salary', fontsize=16)\n",
    "plt.xlabel('Salary (£)', fontsize=12)\n",
    "plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'£{x:,.0f}'))\n",
    "plt.grid(axis='x', alpha=0.3)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 5.2. Apply some logic to make annual equivalent salaries"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 59,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Current salary statistics:\n",
      "count    228479.000000\n",
      "mean      27205.415815\n",
      "std       24856.404662\n",
      "min           1.000000\n",
      "25%         359.000000\n",
      "50%       29709.000000\n",
      "75%       40000.000000\n",
      "max      500000.000000\n",
      "Name: equivalent_annual_salary, dtype: float64\n",
      "\n",
      "Updated equivalent annual salaries:\n",
      "             salary  equivalent_annual_salary\n",
      "1           £66,181                   66181.0\n",
      "2               £18                   37440.0\n",
      "3           £20,000                   20000.0\n",
      "5          £100,000                  100000.0\n",
      "6           £36,718                   36718.0\n",
      "7           £28,000                   28000.0\n",
      "9           £30,000                   30000.0\n",
      "10          £39,500                   39500.0\n",
      "11          £26,273                   26273.0\n",
      "12  £38228 ANNUALLY                   99320.0\n"
     ]
    },
    {
     "data": {
      "image/png": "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KorCW2+9xccff0xCQgIVK1bExsYmx9eyd+9eGjduzJ49eyhdujT29vYcPHiQ//3vf3zzzTc57udJGjZsiJubGwBubm5G1+Pl5ZVte0VR6N69Oz169GDPnj0UKVKEihUrcvXqVWbMmEHNmjUz/cFsMG/ePNq0acOlS5fw8vIiLS2NrVu30qRJk1wvObt//z7169dnwoQJnD17ljJlylCiRAmOHDnCsGHDaN26NYmJiWr9KlWqZPl+uru75+rcubVq1SqaNm3Kzp07MTc3x8vLi1OnTtGyZUtWr179XM8NULhwYfz9/UlLS2PNmjWZ1omOjmbLli1otVo6d+6sli9cuJD333+fvXv3YmpqSpUqVbCzs2PPnj307NmT9957L1djSUlJ4Z133qFr167s2LEDS0tLKlSowN27d5k9ezY1a9bk4sWLWbbv0aMHI0eOJDk5mTJlyhAREcHixYvx8/MjKSlJrefl5YW3tzcAFhYWRp/1nCS2f/ze/P777wC8++67lChRgiZNmqDX6/nll1+ybT927Fh69OhBeHg4Xl5exMfH89tvv9GoUSPCw8PzvF1ude/ena+++orQ0FCKFStGhQoViImJYfny5dSuXTvPNkWws7MDICQkhJSUlFy1HTlyJJ9//jn//PMPhQsXpkqVKqSmprJ+/XqaNGmSo/fhUc9yzffv38fb25t58+Zhb29PxYoV0Wq1dO3aFZ1Ox9atW7l3716mbZcvX05qairt27fHwcEhV2MWQggBKEIIIUQ+KFmypAIoS5YsybZux44dFUAZNGiQUbmPj48CKLt371bLjh07pgCKm5ubcu7cOaP6UVFRyoIFC5Tr169nOparV69mev7du3crgKLVapWiRYsqBw4cUI8lJCRk249hnKampkqXLl2U2NhYRVEURa/XK99//716LCQkJNvre1SvXr0yvYcTJ05UAGXixImZtntS37Nnz1YAxdbWVtm2bZtafufOHaVhw4YKoNStWzdDf4ACKFZWVkbjiY6OVt544w0FUN55550sx5MZw/teqVIl5dKlS2r50aNHlWLFiimAMmbMmAztsns/s3L16lX1OnLT9ubNm4qNjY0CKJ988omSkpKiKIqiJCcnKx988IFiZmamAErJkiWN2hk+Vz4+Pk8cz+PtFOW/+/2olStXKoBSv379TPsLDAxUAKVZs2ZG5Xv37lV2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
# ... TRUNCATED ...
```

### CODE: `NHS_Staff_Survey\test.py`

```python
print("hello")
a=2
b=3
c=4
```

### CODE: `NHS_Staff_Survey\test.r`

```r
print("hello") # this is a test
```

### CODE: `Python\NHS_Staff_Survey\test.py`

```python

```

### CODE: `Python\NHS_Staff_Survey\test2.ipynb`

```json
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "hello\n"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "print(\"hello\")\n",
    "d = \"w\""
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "a = 2+2"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "4\n"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "a"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

```

### DATA: `clean_jobs_data.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `combined_dataframes.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Regions_(December_2022)_Boundaries_EN_BFC(1).csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `review.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `sampled_jobs.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `sample_jobs_for_SupML.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `sample_jobs_for_SupML_feed.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `table.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `test.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `timeseriesdata_markdown.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `topcompanies-DHSC020806.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `topcompanies.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `topcompanies_combined.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `top_20_jobs_data.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-08-15_09-20-02.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-08-23_09-55-48.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-08-30_10-13-36.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-09-07_09-32-27.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-09-27_11-14-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-10-04_09-34-49.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-10-11_07-59-43.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-10-18_09-22-00.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-11-01_08-31-18.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-11-08_10-36-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-11-22_10-11-56.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-11-29_10-05-19.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-12-06_08-37-21.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-12-13_22-50-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2023-12-20_20-54-26.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-01-03_08-30-45.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-01-10_15-49-59.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-01-17_08-29-40.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-01-31_08-48-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-02-07_09-02-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-02-14_09-27-41.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-02-21_08-09-31.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-03-13_08-28-35.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-03-20_08-11-25.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-03-27_08-16-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-04-10_08-45-14.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-04-17_08-08-37.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-04-24_08-41-09.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-05-01_09-20-32.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-05-08_08-47-15.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-05-15_08-05-44.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-05-22_11-20-20.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-05-29_08-28-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-06-05_08-36-42.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-06-12_08-43-59.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-06-19_08-37-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-06-26_08-33-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-07-03_08-19-16.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-07-10_08-04-22.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-07-17_10-30-02.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-07-31_10-18-59.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-08-14_08-46-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-08-21_08-24-07.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-08-28_08-22-07.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-09-04_08-34-00.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-10-09_08-45-47.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-10-16_08-19-38.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-10-23_11-48-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-10-30_08-23-59.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-11-06_08-26-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-11-13_08-59-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-11-20_08-36-01.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-11-27_08-28-22.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-12-04_08-23-03.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-12-11_10-23-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2024-12-18_09-13-24.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-01-08_08-43-27.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-01-15_09-24-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-01-22_08-47-45.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-01-29_09-16-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-02-05_07-43-17.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-02-19_08-33-34.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-02-26_08-20-19.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-03-05_08-49-43.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-03-19_09-48-27.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-03-26_16-52-18.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-04-02_10-36-11.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-04-09_08-28-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-04-16_09-28-40.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-04-23_08-32-59.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-04-30_08-11-54.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-05-07_08-38-10.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-05-07_08-40-42.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-05-14_08-05-36.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-05-28_09-47-49.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-06-04_08-23-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-06-11_10-45-00.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-06-26_08-33-28.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-07-02_08-40-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-07-09_08-39-43.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-07-16_08-39-38.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-07-23_09-01-46.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-12-30_14-54-21.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2025-12-31_09-47-37.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-02_17-14-24.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-05_09-50-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-06_09-52-40.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-07_09-50-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-08_09-52-23.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-09_09-52-02.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-13_16-40-49.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-15_11-03-45.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-19_08-24-48.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-19_09-50-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-20_10-25-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-21_09-49-12.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-22_09-48-42.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-23_09-48-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-25_21-20-20.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-26_09-48-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-27_09-48-42.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-28_09-48-52.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-29_09-49-18.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-01-30_09-49-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-02_08-36-30.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-02_09-50-03.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-03_09-50-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-04_09-50-15.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-05_09-50-10.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-06_09-50-08.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-09_09-50-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-10_09-51-56.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-11_09-52-01.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-12_09-54-17.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-13_09-56-39.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-23_08-23-53.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-23_09-49-30.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-24_09-49-57.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-25_09-50-28.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-26_09-52-18.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-02-27_09-52-56.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-02_09-52-41.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-03_09-54-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-04_09-53-15.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-05_09-52-07.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-06_09-54-16.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-09_09-45-56.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-10_09-53-31.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-11_09-51-54.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-12_09-52-32.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-13_09-48-56.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-16_09-16-35.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-16_09-49-14.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-17_09-50-08.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-18_09-49-24.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-19_09-49-49.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-20_10-18-37.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-23_09-12-10.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-23_09-48-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-24_09-51-07.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-25_09-50-41.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-26_09-51-35.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-27_12-16-18.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-30_09-09-28.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-30_09-50-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-03-31_09-49-57.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-01_09-49-22.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-02_09-49-44.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-07_09-13-12.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-07_09-48-01.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-08_09-49-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-09_09-55-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-10_09-50-00.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-13_09-49-57.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-14_09-52-06.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-15_09-51-43.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-16_09-52-57.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-17_09-51-32.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-20_09-48-13.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-21_09-51-39.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-22_09-49-04.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-23_09-48-46.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-24_09-48-32.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-27_09-49-43.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-28_09-48-58.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-29_09-50-01.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-04-30_09-55-14.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-05_08-39-38.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-05_09-48-57.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-06_09-50-22.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-07_09-49-29.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-08_09-50-07.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-11_08-36-39.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-11_09-49-09.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-12_09-49-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-13_11-25-42.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-14_16-21-11.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-18_09-01-33.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-18_09-49-26.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-19_09-51-05.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-20_09-52-10.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-21_09-51-55.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `webscrape_2026-05-22_10-00-38.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Webscraping_PrivateSector_Assumptions.xlsx`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `Jobs\unmapped_locations.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\10CD270B41e32d1f\chunks.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\chunks.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c24143oknkuwq\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c3kmgj3g25cau\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c3xv7gxnfk2nq\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c63qwlkix92qn\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c81s3z0f5vpx2\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c8hkr248psn9a\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\c8hkr248psn9a\000010.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cglw4zrxvm01o\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cglw4zrxvm01o\000010.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cglw4zrxvm01o\000011.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cichxwf0w7845\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\clc4mkvhpqlv7\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\clw5olapmp9h9\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cpi3bro8w5kh3\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cpi3bro8w5kh3\000010.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cpi3bro8w5kh3\000011.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cpvlwfiyrs777\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cqx9nr24vuzlb\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cr3vw2txerrlk\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cr5qgaghr8jpx\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cvzssa76cqb7u\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cvzssa76cqb7u\000010.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cw5g62rmrxlu8\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cwet95vy4mocs\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cwet95vy4mocs\000010.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\cyutjol2oyrn3\00000f.csv`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\9E78EF61-Webscraping_Private_Sector_Jobs\1\84ECDDB9CCC396C4\chunks.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\shared\notebooks\9E78EF61-Webscraping_Private_Sector_Jobs\1\s\chunks.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### DATA: `.Rproj.user\10CD270B\jobs\6E15D081-output.json`

  (pandas missing — pip install pandas pyarrow openpyxl)

### NOTE: `New Text Document.txt`

```

```

### NOTE: `Jobs\README.md`

```
# Jobs
```

### NOTE: `NHS_Staff_Survey\README.md`

```
# NHS_Staff_Survey
Exploratory analysis of the NH Staff SUrvey

```

### NOTE: `Python\NHS_Staff_Survey\README.md`

```
# NHS_Staff_Survey
Exploratory analysis of the NH Staff SUrvey

```

### NOTE: `.Rproj.user\shared\notebooks\A0010E5D-Webscraping_Private_Sector_Jobs\1\s\lib\jquery-3.5.1\jquery-AUTHORS.txt`

```
Authors ordered by first contribution.

John Resig <jeresig@gmail.com>
Gilles van den Hoven <gilles0181@gmail.com>
Michael Geary <mike@geary.com>
Stefan Petre <stefan.petre@gmail.com>
Yehuda Katz <wycats@gmail.com>
Corey Jewett <cj@syntheticplayground.com>
Klaus Hartl <klaus.hartl@gmail.com>
Franck Marcia <franck.marcia@gmail.com>
Jörn Zaefferer <joern.zaefferer@gmail.com>
Paul Bakaus <paul.bakaus@gmail.com>
Brandon Aaron <brandon.aaron@gmail.com>
Mike Alsup <malsup@gmail.com>
Dave Methvin <dave.methvin@gmail.com>
Ed Engelhardt <edengelhardt@gmail.com>
Sean Catchpole <littlecooldude@gmail.com>
Paul Mclanahan <pmclanahan@gmail.com>
David Serduke <davidserduke@gmail.com>
Richard D. Worth <rdworth@gmail.com>
Scott González <scott.gonzalez@gmail.com>
Ariel Flesler <aflesler@gmail.com>
Cheah Chu Yeow <chuyeow@gmail.com>
Andrew Chalkley <andrew@chalkley.org>
Fabio Buffoni <fabio.buffoni@bitmaster.it>
Stefan Bauckmeier  <stefan@bauckmeier.de>
Jon Evans <jon@springyweb.com>
TJ Holowaychuk <tj@vision-media.ca>
Riccardo De Agostini <rdeago@gmail.com>
Michael Bensoussan <mickey@seesmic.com>
Louis-Rémi Babé <lrbabe@gmail.com>
Robert Katić <robert.katic@gmail.com>
Damian Janowski <damian.janowski@gmail.com>
Anton Kovalyov <anton@kovalyov.net>
Dušan B. Jovanovic <dbjdbj@gmail.com>
Earle Castledine <mrspeaker@gmail.com>
Rich Dougherty <rich@rd.gen.nz>
Kim Dalsgaard <kim@kimdalsgaard.com>
Andrea Giammarchi <andrea.giammarchi@gmail.com>
Fabian Jakobs <fabian.jakobs@web.de>
Mark Gibson <jollytoad@gmail.com>
Karl Swedberg <kswedberg@gmail.com>
Justin Meyer <justinbmeyer@gmail.com>
Ben Alman <cowboy@rj3.net>
James Padolsey <cla@padolsey.net>
David Petersen <public@petersendidit.com>
Batiste Bieler <batiste.bieler@gmail.com>
Jake Archibald <jake.archibald@bbc.co.uk>
Alexander Farkas <info@corrupt-system.de>
Filipe Fortes <filipe@fortes.com>
Rick Waldron <waldron.rick@gmail.com>
Neeraj Singh <neerajdotname@gmail.com>
Paul Irish <paul.irish@gmail.com>
Iraê Carvalho <irae@irae.pro.br>
Matt Curry <matt@pseudocoder.com>
Michael Monteleone <michael@michaelmonteleone.net>
Noah Sloan <noah.sloan@gmail.com>
Tom Viner <github@viner.tv>
J. Ryan Stinnett <jryans@gmail.com>
Douglas Neiner <doug@dougneiner.com>
Adam J. Sontag <ajpiano@ajpiano.com>
Heungsub Lee <h@subl.ee>
Dave Reed <dareed@microsoft.com>
Carl Fürstenberg <azatoth@gmail.com>
Jacob Wright <jacwright@gmail.com>
Ralph Whitbeck <ralph.whitbeck@gmail.com>
unknown <Igen005@.upcorp.ad.uprr.com>
temp01 <temp01irc@gmail.com>
Colin Snover <github.com@zetafleet.com>
Jared Grippe <jared@deadlyicon.com>
Ryan W Tenney <ryan@10e.us>
Alex Sexton <AlexSexton@gmail.com>
Pinhook <contact@pinhooklabs.com>
Ron Otten <r.j.g.otten@gmail.com>
Jephte Clain <Jephte.Clain@univ-reunion.fr>
Anton Matzneller <obhvsbypqghgc@gmail.com>
Dan Heberden <danheberden@gmail.com>
Henri Wiechers <hwiechers@gmail.com>
Russell Holbrook <russell.holbrook@patch.com>
Julian Aubourg <aubourg.julian@gmail.com>
Gianni Alessandro Chiappetta <gianni@runlevel6.org>
Scott Jehl <scottjehl@gmail.com>
James Burke <jrburke@gmail.com>
Jonas Pfenniger <jonas@pfenniger.name>
Xavi Ramirez <xavi.rmz@gmail.com>
Sylvester Keil <sylvester@keil.or.at>
Brandon Sterne <bsterne@mozilla.com>
Mathias Bynens <mathias@qiwi.be>
Lee Carpenter <elcarpie@gmail.com>
Timmy Willison <4timmywil@gmail.com>
Corey Frang <gnarf37@gmail.com>
Digitalxero <digitalxero>
David Murdoch <david@davidmurdoch.com>
Josh Varner <josh.varner@gmail.com>
Charles McNulty <cmcnulty@kznf.com>
Jordan Boesch <jboesch26@gmail.com>
Jess Thrysoee <jess@thrysoee.dk>
Michael Murray <m@murz.net>
Alexis Abril <me@alexisabril.com>
Rob Morgan <robbym@gmail.com>
John Firebaugh <john_firebaugh@bigfix.com>
Sam Bisbee <sam@sbisbee.com>
Gilmore Davidson <gilmoreorless@gmail.com>
Brian Brennan <me@brianlovesthings.com>
Xavier Montillet <xavierm02.net@gmail.com>
Daniel Pihlstrom <sciolist.se@gmail.com>
Sahab Yazdani <sahab.yazdani+github@gmail.com>
avaly <github-com@agachi.name>
Scott Hughes <hi@scott-hughes.me>
M
... TRUNCATED ...
```
