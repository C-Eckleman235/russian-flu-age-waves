"""First look at Hanlon's London weekly mortality data across the 1889-95 waves.

Data: W. Walker Hanlon (2023), "Weekly Mortality by Cause of Death in London,
1870-1939", UK Data Service, DOI 10.5255/UKDA-SN-855064. Open, no registration.
Download: https://reshare.ukdataservice.ac.uk/855064/1/mortality_by_cause_weekly_data.dta

Pass the .dta path as argv[1]. Prints age distribution of deaths per wave.

NOT excess mortality. These are shares of deaths, with no population denominators
and no baseline subtraction. Preliminary only.
"""
import sys
import pandas as pd

BRACKETS = ["age_0_1", "age_1_5", "age_5_20", "age_20_40", "age_40_60", "age_60_plus"]

# Wave windows read off the influenza-coded weekly peaks in this same data.
WAVES = {
    "W1 1889-90 (Dec-Feb)":     ("1889-11-15", "1890-02-28"),
    "W2 1891 spring (Apr-Jun)": ("1891-04-01", "1891-06-30"),
    "W3 1891-92 (Dec-Feb)":     ("1891-12-01", "1892-02-29"),
    "W4 1893-94 (Nov-Feb)":     ("1893-11-01", "1894-02-28"),
    "W5 1895 (Feb-Apr)":        ("1895-02-01", "1895-04-15"),
}


def shares(d, label):
    print(f"=== {label}: % of deaths by age bracket ===")
    head = " ".join(f"{c.replace('age_', ''):>8}" for c in BRACKETS)
    print(f"{'wave':26} {'total':>7} {head}")
    for w, (a, b) in WAVES.items():
        s = d[(d.date >= a) & (d.date <= b)][BRACKETS].sum()
        t = s.sum()
        if not t:
            continue
        print(f"{w:26} {int(t):7d} " +
              " ".join(f"{100 * s[c] / t:7.1f}%" for c in BRACKETS))
    print()


def main(path):
    df = pd.read_stata(path)
    shares(df[df.cause == "INFLUENZA"], "INFLUENZA-CODED")
    shares(df[df.category == "ALL_CAUSES"], "ALL-CAUSE")

    ac = df[(df.category == "ALL_CAUSES") & df.year.between(1888, 1896)]
    print("Largest all-cause weeks, 1888-1896:")
    print(ac.nlargest(10, "age_all")[["date", "age_all"] + BRACKETS].to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1])
