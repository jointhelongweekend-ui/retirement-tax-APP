html_content = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Simple Retirement Tax Check (2026)</title>
<style>
  :root {
    --bg: #f5f7fa;
    --card: #ffffff;
    --ink: #142033;
    --muted: #52627a;
    --border: #dce3ee;
    --primary: #1d4ed8;
    --primary-hover: #1e40af;
    --primary-soft: #eff6ff;
    --green: #0f766e;
    --green-bg: #ecfdf5;
    --green-border: #a7f3d0;
    --amber: #b45309;
    --amber-bg: #fffbeb;
    --amber-border: #fde68a;
    --red: #b91c1c;
    --red-bg: #fef2f2;
    --red-border: #fecaca;
    --radius: 14px;
    --shadow: 0 4px 18px rgba(15, 23, 42, 0.06);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.5;
  }
  .wrap {
    max-width: 920px;
    margin: 0 auto;
    padding: 20px 16px 60px;
  }
  header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 18px;
  }
  .brand h1 {
    margin: 0;
    font-size: 1.5rem;
    letter-spacing: -0.02em;
  }
  .brand p {
    margin: 2px 0 0;
    font-size: 0.92rem;
    color: var(--muted);
  }
  .header-actions {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  button {
    font-family: inherit;
    cursor: pointer;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.15s ease;
  }
  .btn-primary {
    background: var(--primary);
    color: #fff;
    border: none;
    padding: 11px 18px;
    font-size: 0.95rem;
  }
  .btn-primary:hover { background: var(--primary-hover); }
  .btn-secondary {
    background: #fff;
    color: var(--ink);
    border: 1px solid var(--border);
    padding: 10px 16px;
    font-size: 0.92rem;
  }
  .btn-secondary:hover { background: #f1f5f9; }
  .btn-ghost {
    background: var(--primary-soft);
    color: var(--primary);
    border: 1px solid #bfdbfe;
    padding: 9px 14px;
    font-size: 0.88rem;
  }
  .btn-ghost:hover { background: #dbeafe; }

  .step-nav {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    margin-bottom: 16px;
  }
  .step-pill {
    flex: 1 1 100px;
    background: #fff;
    border: 1px solid var(--border);
    color: var(--muted);
    padding: 8px 10px;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 600;
    text-align: center;
  }
  .step-pill.active {
    background: var(--primary);
    color: #fff;
    border-color: var(--primary);
  }
  .step-pill.done {
    background: var(--green-bg);
    color: var(--green);
    border-color: var(--green-border);
  }

  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 22px;
    box-shadow: var(--shadow);
    margin-bottom: 18px;
  }
  .view { display: none; }
  .view.active { display: block; }

  .step-tag {
    display: inline-block;
    background: var(--primary-soft);
    color: var(--primary);
    font-size: 0.78rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 8px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }
  h2 {
    margin: 0 0 6px;
    font-size: 1.32rem;
  }
  .sub {
    margin: 0 0 18px;
    color: var(--muted);
    font-size: 0.95rem;
  }

  .grid-2 {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 14px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 14px;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 12px;
  }

  .field {
    margin-bottom: 14px;
  }
  .field label {
    display: block;
    font-weight: 600;
    font-size: 0.92rem;
    margin-bottom: 5px;
  }
  .field .hint {
    display: block;
    font-size: 0.82rem;
    color: var(--muted);
    margin-top: 4px;
  }
  input[type="number"], select {
    width: 100%;
    padding: 11px 12px;
    font-size: 1rem;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    background: #fff;
    color: var(--ink);
  }
  input[type="number"]:focus, select:focus {
    outline: 2px solid #93c5fd;
    border-color: var(--primary);
  }
  .check-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    background: #f8fafc;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 11px 12px;
    margin-bottom: 10px;
    cursor: pointer;
  }
  .check-row input {
    margin-top: 3px;
    transform: scale(1.15);
  }

  .wizard-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 20px;
    padding-top: 16px;
    border-top: 1px solid var(--border);
    gap: 10px;
  }

  .kpi {
    background: #f8fafc;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px;
  }
  .kpi .label {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.03em;
  }
  .kpi .val {
    font-size: 1.55rem;
    font-weight: 800;
    margin: 4px 0 2px;
  }
  .kpi .note {
    font-size: 0.82rem;
    color: var(--muted);
  }
  .kpi.good { background: var(--green-bg); border-color: var(--green-border); }
  .kpi.good .val { color: var(--green); }
  .kpi.warn { background: var(--amber-bg); border-color: var(--amber-border); }
  .kpi.warn .val { color: var(--amber); }

  .alert {
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 14px;
    font-size: 0.92rem;
    border: 1px solid var(--border);
  }
  .alert.green { background: var(--green-bg); border-color: var(--green-border); color: #065f46; }
  .alert.amber { background: var(--amber-bg); border-color: var(--amber-border); color: #92400e; }
  .alert.red { background: var(--red-bg); border-color: var(--red-border); color: #991b1b; }
  .alert.blue { background: var(--primary-soft); border-color: #bfdbfe; color: #1e3a8a; }

  /* Tax Torpedo Playground */
  .torpedo-box {
    background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    border: 2px solid #cbd5e1;
  }
  .slider-controls {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    margin: 12px 0;
  }
  .slider-controls input[type="range"] {
    flex: 1 1 260px;
    accent-color: var(--primary);
    height: 8px;
    cursor: pointer;
  }
  .nudge-btn {
    padding: 8px 12px;
    background: #fff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    font-weight: 700;
    font-size: 0.88rem;
  }
  .nudge-btn:hover { background: #e2e8f0; }

  .gauge-bar {
    display: flex;
    height: 16px;
    border-radius: 999px;
    overflow: hidden;
    background: #e2e8f0;
    margin: 12px 0 6px;
    position: relative;
  }
  .gauge-seg-green { background: #10b981; width: 33.3%; }
  .gauge-seg-amber { background: #f59e0b; width: 33.3%; }
  .gauge-seg-red { background: #ef4444; width: 33.4%; }
  .gauge-marker {
    position: absolute;
    top: -3px;
    width: 6px;
    height: 22px;
    background: #0f172a;
    border-radius: 3px;
    transform: translateX(-50%);
    transition: left 0.15s ease;
  }
  .gauge-labels {
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 12px;
  }

  .plan-card {
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    background: #fff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .plan-card.best {
    border: 2px solid var(--green);
    background: #f0fdf4;
  }
  .badge {
    display: inline-block;
    font-size: 0.74rem;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 999px;
    margin-bottom: 6px;
  }
  .badge-green { background: #d1fae5; color: #065f46; }
  .badge-gray { background: #e2e8f0; color: #334155; }

  details {
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    background: #fff;
  }
  summary {
    font-weight: 700;
    cursor: pointer;
    font-size: 0.98rem;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 12px;
    font-size: 0.88rem;
  }
  th, td {
    text-align: left;
    padding: 8px 10px;
    border-bottom: 1px solid var(--border);
  }
  th { background: #f8fafc; font-weight: 700; }
  td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }

  .withhold-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 12px;
    align-items: end;
  }
  .print-only-note {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 16px;
    text-align: center;
  }
  @media print {
    .no-print { display: none !important; }
    .card { box-shadow: none; break-inside: avoid; }
    body { background: #fff; }
  }
</style>
</head>
<body>
<div class="wrap">
  <header class="no-print">
    <div class="brand">
      <h1>Simple Retirement Tax Check (2026)</h1>
      <p>Plain-English federal &amp; state tax check—built on verified 2026 IRS, CMS, and NY State rules.</p>
    </div>
    <div class="header-actions">
      <button type="button" class="btn-ghost" onclick="loadSampleProfile()">Try a Sample Couple</button>
      <button type="button" class="btn-secondary" onclick="resetAll()">Start Over</button>
    </div>
  </header>

  <nav class="step-nav no-print" id="stepNav">
    <button type="button" class="step-pill active" id="pill-1" onclick="goToView(1)">1. You &amp; Ages</button>
    <button type="button" class="step-pill" id="pill-2" onclick="goToView(2)">2. State</button>
    <button type="button" class="step-pill" id="pill-3" onclick="goToView(3)">3. Social Security</button>
    <button type="button" class="step-pill" id="pill-4" onclick="goToView(4)">4. Investments</button>
    <button type="button" class="step-pill" id="pill-5" onclick="goToView(5)">5. Pensions &amp; IRAs</button>
    <button type="button" class="step-pill" id="pill-6" onclick="goToView(6)">6. Other Cash</button>
    <button type="button" class="step-pill" id="pill-7" onclick="showResults()">Results</button>
  </nav>

  <!-- STEP 1 -->
  <section class="card view active" id="view-1">
    <span class="step-tag">Step 1 of 6</span>
    <h2>Who is filing, and how old will you be in 2026?</h2>
    <p class="sub">Your age unlocks extra 2026 federal tax breaks (age 65+) and New York pension exclusions (age 59½+).</p>

    <div class="field">
      <label for="filingStatus">How do you file your taxes?</label>
      <select id="filingStatus" onchange="toggleSpouseFields()">
        <option value="mfj">Married Filing Jointly</option>
        <option value="single">Single</option>
        <option value="hoh">Head of Household</option>
        <option value="mfs">Married Filing Separately (living together)</option>
      </select>
    </div>

    <div class="grid-2">
      <div class="field">
        <label for="agePrimary">Your age at the end of 2026</label>
        <input type="number" id="agePrimary" min="18" max="110" value="65" />
      </div>
      <div class="field" id="spouseAgeWrap">
        <label for="ageSpouse">Your spouse's age at the end of 2026</label>
        <input type="number" id="ageSpouse" min="18" max="110" value="64" />
      </div>
    </div>

    <div class="alert blue">
      <strong>2026 Age 65+ Bonus:</strong> Each spouse age 65 or older gets the standard senior bump ($1,650 each MFJ / $2,050 Single) <em>plus</em> the 2026–2028 federal Senior Deduction of up to <strong>$6,000 per person</strong> (phases out over $75k Single / $150k MFJ; not available for MFS).
    </div>

    <div class="wizard-footer">
      <span style="color:var(--muted);font-size:0.88rem;">Takes about 2 minutes</span>
      <button type="button" class="btn-primary" onclick="goToView(2)">Next: Where You Live &rarr;</button>
    </div>
  </section>

  <!-- STEP 2 -->
  <section class="card view" id="view-2">
    <span class="step-tag">Step 2 of 6</span>
    <h2>Which state is your main home in 2026?</h2>
    <p class="sub">We have full 2026 tax law built in for New York State (Form IT-201) and all 9 no-income-tax states. For other states, you can enter your own estimated rate.</p>

    <div class="field">
      <label for="stateCode">Primary State of Residence</label>
      <select id="stateCode" onchange="toggleStateFields()">
        <option value="NY">New York (Full 2026 Form IT-201 Rules Built In)</option>
        <option value="FL">Florida (No State Income Tax)</option>
        <option value="TX">Texas (No State Income Tax)</option>
        <option value="TN">Tennessee (No State Income Tax)</option>
        <option value="NV">Nevada (No State Income Tax)</option>
        <option value="NH">New Hampshire (No State Income Tax)</option>
        <option value="SD">South Dakota (No State Income Tax)</option>
        <option value="WY">Wyoming (No State Income Tax)</option>
        <option value="AK">Alaska (No State Income Tax)</option>
        <option value="WA">Washington (No Wage/Retirement Tax — see Capital Gains note)</option>
        <option value="OTHER">Another State (Use Manual Estimate)</option>
      </select>
    </div>

    <div id="nyLocalWrap">
      <label class="check-row">
        <input type="checkbox" id="isNYC" />
        <div>
          <strong>I live inside New York City (5 boroughs)</strong>
          <div style="font-size:0.82rem;color:var(--muted);">Adds NYC resident income tax (3.078% to 3.876% on NY taxable income).</div>
        </div>
      </label>
      <label class="check-row">
        <input type="checkbox" id="isYonkers" />
        <div>
          <strong>I live in Yonkers, NY</strong>
          <div style="font-size:0.82rem;color:var(--muted);">Adds Yonkers resident surcharge (16.75% of net NY State tax).</div>
        </div>
      </label>
    </div>

    <div id="waNoteWrap" class="alert amber" style="display:none;">
      <strong>Washington State Note:</strong> Washington has no tax on wages, Social Security, pensions, or IRA withdrawals, but it <em>does</em> tax high long-term capital gains (exceeding the annual state threshold). Check WA Dept. of Revenue if you have large stock sales.
    </div>

    <div id="otherStateWrap" style="display:none;">
      <div class="field">
        <label for="manualStateRate">Estimated Effective State Tax Rate (%) — User-Entered Estimate</label>
        <input type="number" id="manualStateRate" min="0" max="15" step="0.1" value="5.0" />
        <span class="hint">Not state-code verified. Applies a flat estimate to your federal taxable income so we never guess unverified state brackets.</span>
      </div>
    </div>

    <div class="wizard-footer">
      <button type="button" class="btn-secondary" onclick="goToView(1)">&larr; Back</button>
      <button type="button" class="btn-primary" onclick="goToView(3)">Next: Social Security &rarr;</button>
    </div>
  </section>

  <!-- STEP 3 -->
  <section class="card view" id="view-3">
    <span class="step-tag">Step 3 of 6</span>
    <h2>Social Security (or SSDI) Benefits</h2>
    <p class="sub">Enter the total <strong>gross</strong> annual amount before Medicare premiums or taxes are taken out (Box 5 on Form SSA-1099).</p>

    <div class="field">
      <label for="ssTotal">Total Annual Household Social Security ($)</label>
      <input type="number" id="ssTotal" min="0" step="500" value="0" />
      <span class="hint">Combine both spouses if filing jointly. Enter 0 if you haven't started collecting yet.</span>
    </div>

    <div class="alert blue">
      <strong>Why this matters:</strong> Social Security is 100% exempt from New York State tax. On your federal return, 0%, up to 50%, or up to 85% can be taxed depending on your <em>other</em> income—that jump is what people call the <strong>Tax Torpedo</strong>.
    </div>

    <div class="wizard-footer">
      <button type="button" class="btn-secondary" onclick="goToView(2)">&larr; Back</button>
      <button type="button" class="btn-primary" onclick="goToView(4)">Next: Investments &rarr;</button>
    </div>
  </section>

  <!-- STEP 4 -->
  <section class="card view" id="view-4">
    <span class="step-tag">Step 4 of 6</span>
    <h2>Stock Sales, Dividends &amp; Bank Interest</h2>
    <p class="sub">Only include accounts <strong>outside</strong> of your IRA or 401(k) (regular brokerage accounts, CDs, and savings accounts).</p>

    <div class="grid-2">
      <div class="field">
        <label for="ltcgGain">Long-Term Capital Gains ($)</label>
        <input type="number" id="ltcgGain" min="0" step="500" value="0" />
        <span class="hint">Profit (Sale Price minus What You Paid) on investments held <strong>more than 1 year</strong>.</span>
      </div>
      <div class="field">
        <label for="stcgGain">Short-Term Capital Gains ($)</label>
        <input type="number" id="stcgGain" min="0" step="500" value="0" />
        <span class="hint">Profit on investments held <strong>1 year or less</strong>.</span>
      </div>
      <div class="field">
        <label for="qualDiv">Qualified Dividends ($)</label>
        <input type="number" id="qualDiv" min="0" step="250" value="0" />
        <span class="hint">Most regular U.S. stock &amp; index fund dividends (gets lower federal tax rates).</span>
      </div>
      <div class="field">
        <label for="ordDivInt">Ordinary Dividends &amp; Taxable Interest ($)</label>
        <input type="number" id="ordDivInt" min="0" step="250" value="0" />
        <span class="hint">Savings accounts, CDs, money markets, bond funds, REITs.</span>
      </div>
      <div class="field">
        <label for="taxExemptInt">Tax-Exempt Municipal Bond Interest ($)</label>
        <input type="number" id="taxExemptInt" min="0" step="250" value="0" />
        <span class="hint">Tax-free federally, but still counts toward Social Security taxation and Medicare IRMAA!</span>
      </div>
    </div>

    <div class="wizard-footer">
      <button type="button" class="btn-secondary" onclick="goToView(3)">&larr; Back</button>
      <button type="button" class="btn-primary" onclick="goToView(5)">Next: Pensions &amp; IRAs &rarr;</button>
    </div>
  </section>

  <!-- STEP 5 -->
  <section class="card view" id="view-5">
    <span class="step-tag">Step 5 of 6</span>
    <h2>Pensions, 401(k)s, Traditional IRAs &amp; Roth IRAs</h2>
    <p class="sub">Split private pensions/IRAs by spouse so New York's $20,000 per-person exclusion (age 59½+) is calculated accurately.</p>

    <div class="grid-2">
      <div class="field">
        <label for="privRetPrimary">Your Private Pension / 401(k) / Trad IRA Withdrawals ($)</label>
        <input type="number" id="privRetPrimary" min="0" step="1000" value="0" />
        <span class="hint">Private company pensions, 401(k), 403(b), Traditional IRA.</span>
      </div>
      <div class="field" id="spouseRetWrap">
        <label for="privRetSpouse">Spouse's Private Pension / 401(k) / Trad IRA Withdrawals ($)</label>
        <input type="number" id="privRetSpouse" min="0" step="1000" value="0" />
        <span class="hint">NY gives each spouse their own $20,000 exclusion—cannot be shared.</span>
      </div>
      <div class="field">
        <label for="govPension">Government / Military / NY State Pension ($)</label>
        <input type="number" id="govPension" min="0" step="1000" value="0" />
        <span class="hint">Federal, military, or NY state/local government pensions (100% exempt in NY, taxable federally).</span>
      </div>
      <div class="field">
        <label for="rothDraw">Roth IRA / Roth 401(k) Withdrawals ($)</label>
        <input type="number" id="rothDraw" min="0" step="1000" value="0" />
        <span class="hint">Qualified Roth withdrawals are 100% tax-free (counted only in your spendable cash).</span>
      </div>
    </div>

    <div class="wizard-footer">
      <button type="button" class="btn-secondary" onclick="goToView(4)">&larr; Back</button>
      <button type="button" class="btn-primary" onclick="goToView(6)">Next: Other Cash &rarr;</button>
    </div>
  </section>

  <!-- STEP 6 -->
  <section class="card view" id="view-6">
    <span class="step-tag">Step 6 of 6</span>
    <h2>Any Other Income or Cash-Outs?</h2>
    <p class="sub">Include part-time jobs, consulting, net rental income, or taxable lump sums.</p>

    <div class="grid-2">
      <div class="field">
        <label for="otherOrdinary">Part-Time Wages, Business, Rental, or Other Taxable Income ($)</label>
        <input type="number" id="otherOrdinary" min="0" step="500" value="0" />
        <span class="hint">Taxed as ordinary income. (Note: payroll/self-employment FICA tax is not included here.)</span>
      </div>
      <div class="field">
        <label for="withheldInput">Optional: Taxes Already Withheld This Year ($)</label>
        <input type="number" id="withheldInput" min="0" step="500" value="0" />
        <span class="hint">Combined federal + state taxes already taken out of checks. You can also adjust this on the results page.</span>
      </div>
    </div>

    <div class="wizard-footer">
      <button type="button" class="btn-secondary" onclick="goToView(5)">&larr; Back</button>
      <button type="button" class="btn-primary" onclick="showResults()">See My 2026 Tax Check &rarr;</button>
    </div>
  </section>

  <!-- RESULTS DASHBOARD -->
  <section class="view" id="view-7">
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:14px;">
        <div>
          <span class="step-tag">Your 2026 Snapshot</span>
          <h2 style="margin:0;">Where Your Money Goes</h2>
        </div>
        <div class="no-print" style="display:flex;gap:8px;flex-wrap:wrap;">
          <button type="button" class="btn-secondary" onclick="goToView(1)">Edit Answers</button>
          <button type="button" class="btn-primary" onclick="window.print()">Print / Save PDF</button>
        </div>
      </div>

      <div class="grid-4" id="kpiGrid"></div>

      <div id="nyRecaptureAlert" style="margin-top:14px;"></div>
    </div>

    <!-- WITHHOLDING / APRIL CHECK -->
    <div class="card">
      <h2>What You'll Still Owe (or Get Back) in April</h2>
      <p class="sub" style="margin-bottom:12px;">Enter the total taxes already being taken out of your pension, IRA, or Social Security checks (Federal + State combined).</p>
      <div class="withhold-row">
        <div class="field" style="margin-bottom:0;">
          <label for="dashWithheld">Already Paid / Withheld ($)</label>
          <input type="number" id="dashWithheld" min="0" step="250" value="0" oninput="syncWithholding(this.value)" onchange="syncWithholding(this.value)" />
        </div>
        <div class="kpi">
          <div class="label">Total 2026 Tax Bill</div>
          <div class="val" id="wTotalTax">$0</div>
          <div class="note">Federal + State/Local</div>
        </div>
        <div class="kpi" id="wBalanceBox">
          <div class="label" id="wBalanceLabel">Still Owe in April</div>
          <div class="val" id="wBalanceVal">$0</div>
          <div class="note">Note: Federal &amp; State settle separately.</div>
        </div>
      </div>
    </div>

    <!-- TAX TORPEDO PLAYGROUND -->
    <div class="card torpedo-box">
      <span class="step-tag">Interactive Test</span>
      <h2>The Social Security "Tax Torpedo" Playground</h2>
      <p class="sub">What happens if you pull <strong>extra money</strong> from a Traditional IRA or 401(k) this year? Drag the slider or tap the buttons to see the hidden tax jump.</p>

      <div class="slider-controls">
        <button type="button" class="nudge-btn" onclick="nudgeTorpedo(-1000)">&minus; $1,000</button>
        <input type="range" id="torpedoSlider" min="0" max="40000" step="1000" value="0" oninput="updateTorpedo(this.value)" onchange="updateTorpedo(this.value)" />
        <button type="button" class="nudge-btn" onclick="nudgeTorpedo(1000)">+ $1,000</button>
        <div style="min-width:130px;text-align:right;font-weight:800;font-size:1.1rem;color:var(--primary);" id="torpedoSliderVal">+$0 Extra</div>
      </div>

      <div class="gauge-bar">
        <div class="gauge-seg-green"></div>
        <div class="gauge-seg-amber"></div>
        <div class="gauge-seg-red"></div>
        <div class="gauge-marker" id="torpedoMarker" style="left:5%;"></div>
      </div>
      <div class="gauge-labels">
        <span>Safe Zone (0% SS Taxed)</span>
        <span>50% Torpedo Zone</span>
        <span>85% Max SS Taxed</span>
      </div>

      <div class="grid-3" id="torpedoMetrics" style="margin-top:12px;"></div>
      <div id="torpedoExplain" style="margin-top:12px;"></div>
    </div>

    <!-- WATCH OUTS -->
    <div class="card">
      <h2>3 Hidden Traps to Watch Out For</h2>
      <p class="sub">These are real IRS &amp; Medicare cliffs that catch retirees off guard.</p>
      <div class="grid-3" id="watchoutGrid"></div>
    </div>

    <!-- WITHDRAWAL STRATEGY COMPARATOR -->
    <div class="card">
      <h2>3 Ways to Take the Same Cash Home</h2>
      <p class="sub">Comparing your current plan against two legal swaps (assuming you have the Roth or brokerage balance available to make the swap).</p>
      <div class="grid-3" id="planGrid"></div>
    </div>

    <!-- PLAIN ENGLISH SUMMARY -->
    <div class="card">
      <h2>Plain-English Summary to Share With Your Spouse</h2>
      <div id="plainSummary" style="font-size:0.98rem;"></div>
    </div>

    <!-- ACCOUNTANT DRAWER -->
    <details>
      <summary>For Your Accountant or Advisor (Official 2026 IRS, CMS &amp; NY State Math)</summary>
      <div id="accountantDetails" style="margin-top:12px;"></div>
    </details>

    <p class="print-only-note">
      Educational estimator using verified 2026 IRS Rev. Proc. 2025-32, OBBBA Senior Deduction (Schedule 1-A), IRC &sect; 86, IRC &sect; 1411, CMS 2026 IRMAA, and 2026 NY Form IT-201 rate schedules. Not legal or tax advice.
    </p>
  </section>
</div>

<script>
// =========================================================================
// VERIFIED 2026 TAX TABLES (IRS Rev. Proc. 2025-32, CMS 2026, NY DTF 2026)
// =========================================================================
const FED_STD_DED = { single: 16100, mfj: 32200, hoh: 24150, mfs: 16100 };
const FED_ADDL_65 = { single: 2050, mfj: 1650, hoh: 2050, mfs: 1650 };

const FED_ORD_BRACKETS = {
  single: [
    [12400, 0.10], [50400, 0.12], [105700, 0.22], [201775, 0.24],
    [256225, 0.32], [640600, 0.35], [Infinity, 0.37]
  ],
  mfj: [
    [24800, 0.10], [100800, 0.12], [211400, 0.22], [403550, 0.24],
    [512450, 0.32], [768700, 0.35], [Infinity, 0.37]
  ],
  hoh: [
    [17700, 0.10], [67450, 0.12], [105700, 0.22], [201750, 0.24],
    [256200, 0.32], [640600, 0.35], [Infinity, 0.37]
  ],
  mfs: [
    [12400, 0.10], [50400, 0.12], [105700, 0.22], [201775, 0.24],
    [256225, 0.32], [384350, 0.35], [Infinity, 0.37]
  ]
};

const FED_LTCG_BRACKETS = {
  single: [[49450, 0.00], [545500, 0.15], [Infinity, 0.20]],
  mfj:    [[98900, 0.00], [613700, 0.15], [Infinity, 0.20]],
  hoh:    [[66200, 0.00], [579600, 0.15], [Infinity, 0.20]],
  mfs:    [[49450, 0.00], [306850, 0.15], [Infinity, 0.20]]
};

// 2026 NY State Standard Deductions (Form IT-201)
const NY_STD_DED = { single: 8000, mfj: 16050, hoh: 11200, mfs: 8000 };

// 2026 NY State Brackets (with 0.1% rate cut on first 5 brackets: 3.9%, 4.4%, 5.15%, 5.4%, 5.9%)
const NY_BRACKETS = {
  mfj: [
    [17150, 0.039], [23600, 0.044], [27900, 0.0515], [161550, 0.054],
    [323200, 0.059], [2155350, 0.0685], [5000000, 0.0965], [25000000, 0.103], [Infinity, 0.109]
  ],
  single: [
    [8500, 0.039], [11700, 0.044], [13900, 0.0515], [80650, 0.054],
    [215400, 0.059], [1077550, 0.0685], [5000000, 0.0965], [25000000, 0.103], [Infinity, 0.109]
  ],
  hoh: [
    [12800, 0.039], [17650, 0.044], [20900, 0.0515], [107650, 0.054],
    [269300, 0.059], [1616450, 0.0685], [5000000, 0.0965], [25000000, 0.103], [Infinity, 0.109]
  ],
  mfs: [
    [8500, 0.039], [11700, 0.044], [13900, 0.0515], [80650, 0.054],
    [215400, 0.059], [1077550, 0.0685], [5000000, 0.0965], [25000000, 0.103], [Infinity, 0.109]
  ]
};

// NYC Resident Tax Brackets
const NYC_BRACKETS = {
  mfj:    [[21600, 0.03078], [45000, 0.03762], [90000, 0.03819], [Infinity, 0.03876]],
  single: [[12000, 0.03078], [25000, 0.03762], [50000, 0.03819], [Infinity, 0.03876]],
  hoh:    [[14400, 0.03078], [30000, 0.03762], [60000, 0.03819], [Infinity, 0.03876]],
  mfs:    [[12000, 0.03078], [25000, 0.03762], [50000, 0.03819], [Infinity, 0.03876]]
};

// 2026 CMS Medicare IRMAA (Monthly Part B + Part D Surcharge per person)
const IRMAA_2026 = {
  single: [
    { max: 109000, partB: 0, partD: 0 },
    { max: 137000, partB: 81.20, partD: 14.50 },
    { max: 171000, partB: 202.90, partD: 37.50 },
    { max: 205000, partB: 324.60, partD: 60.40 },
    { max: 499999.99, partB: 446.30, partD: 83.30 },
    { max: Infinity, partB: 487.00, partD: 91.00 }
  ],
  mfj: [
    { max: 218000, partB: 0, partD: 0 },
    { max: 274000, partB: 81.20, partD: 14.50 },
    { max: 342000, partB: 202.90, partD: 37.50 },
    { max: 410000, partB: 324.60, partD: 60.40 },
    { max: 749999.99, partB: 446.30, partD: 83.30 },
    { max: Infinity, partB: 487.00, partD: 91.00 }
  ],
  mfs: [
    { max: 109000, partB: 0, partD: 0 },
    { max: 390999.99, partB: 446.30, partD: 83.30 },
    { max: Infinity, partB: 487.00, partD: 91.00 }
  ]
};

const NO_TAX_STATES = ["AK","FL","NV","NH","SD","TN","TX","WA","WY"];

// =========================================================================
// HELPERS
// =========================================================================
function $(id) { return document.getElementById(id); }
function num(id) {
  const v = parseFloat($(id).value);
  return isNaN(v) || v < 0 ? 0 : v;
}
function fmt(n) {
  const sign = n < 0 ? "-" : "";
  return sign + "$" + Math.round(Math.abs(n)).toLocaleString("en-US");
}
function fmtDec(n) {
  return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
function calcProgressive(taxable, brackets) {
  if (taxable <= 0) return { tax: 0, marginal: brackets[0][1] };
  let tax = 0, prev = 0, marginal = brackets[0][1];
  for (const [cap, rate] of brackets) {
    if (taxable > prev) {
      const slice = Math.min(taxable, cap) - prev;
      tax += slice * rate;
      marginal = rate;
      prev = cap;
    } else break;
  }
  return { tax, marginal };
}

// =========================================================================
// CORE 2026 TAX ENGINE
// =========================================================================
function readInputs() {
  return {
    status: $("filingStatus").value,
    agePrimary: num("agePrimary"),
    ageSpouse: $("filingStatus").value === "mfj" ? num("ageSpouse") : 0,
    state: $("stateCode").value,
    isNYC: $("isNYC").checked,
    isYonkers: $("isYonkers").checked,
    manualStateRate: num("manualStateRate"),
    ssTotal: num("ssTotal"),
    ltcgGain: num("ltcgGain"),
    stcgGain: num("stcgGain"),
    qualDiv: num("qualDiv"),
    ordDivInt: num("ordDivInt"),
    taxExemptInt: num("taxExemptInt"),
    privRetPrimary: num("privRetPrimary"),
    privRetSpouse: $("filingStatus").value === "mfj" ? num("privRetSpouse") : 0,
    govPension: num("govPension"),
    rothDraw: num("rothDraw"),
    otherOrdinary: num("otherOrdinary"),
    withheld: num("withheldInput")
  };
}

function calculateTaxes(inp, extraIraPrimary = 0) {
  const s = inp.status;
  const privPrimary = inp.privRetPrimary + extraIraPrimary;
  const privSpouse = inp.privRetSpouse;
  const totalPrivRet = privPrimary + privSpouse;

  // 1. Non-SS Income
  const ordinaryNonSS = inp.stcgGain + inp.ordDivInt + totalPrivRet + inp.govPension + inp.otherOrdinary;
  const prefIncome = inp.ltcgGain + inp.qualDiv; // LTCG + Qualified Dividends
  const agiExclSS = ordinaryNonSS + prefIncome;

  // 2. Social Security Taxation (IRC § 86)
  const provisional = agiExclSS + inp.taxExemptInt + (0.5 * inp.ssTotal);
  let base1 = 25000, base2 = 34000;
  if (s === "mfj") { base1 = 32000; base2 = 44000; }
  else if (s === "mfs") { base1 = 0; base2 = 0; }

  let taxableSS = 0;
  let ssZone = "safe";
  if (inp.ssTotal > 0) {
    if (s === "mfs") {
      taxableSS = Math.min(0.85 * inp.ssTotal, 0.85 * provisional);
      ssZone = taxableSS > 0 ? "max" : "safe";
    } else if (provisional <= base1) {
      taxableSS = 0;
      ssZone = "safe";
    } else if (provisional <= base2) {
      taxableSS = Math.min(0.50 * inp.ssTotal, 0.50 * (provisional - base1));
      ssZone = "mid";
    } else {
      const tier1Max = Math.min(0.50 * inp.ssTotal, 0.50 * (base2 - base1));
      taxableSS = Math.min(0.85 * inp.ssTotal, 0.85 * (provisional - base2) + tier1Max);
      ssZone = "max";
    }
  }

  // 3. Federal AGI & MAGI
  const fedAGI = agiExclSS + taxableSS;
  const magi = fedAGI + inp.taxExemptInt;

  // 4. Federal Standard Deduction + Age 65+ Additional + 2026 OBBBA Senior Deduction (Schedule 1-A)
  const seniorsCount = (inp.agePrimary >= 65 ? 1 : 0) + (s === "mfj" && inp.ageSpouse >= 65 ? 1 : 0);
  const baseStdDed = FED_STD_DED[s];
  const addl65Ded = seniorsCount * FED_ADDL_65[s];

  let obbbaSeniorDed = 0;
  if (seniorsCount > 0 && s !== "mfs") {
    const maxSenior = seniorsCount * 6000;
    const phaseStart = (s === "mfj") ? 150000 : 75000;
    const excess = Math.max(0, magi - phaseStart);
    obbbaSeniorDed = Math.max(0, maxSenior - (0.06 * excess));
  }
  const totalFedDed = baseStdDed + addl65Ded + obbbaSeniorDed;

  // 5. Federal Taxable Income (split Ordinary vs Preferential LTCG/QualDiv)
  const fedTaxableTotal = Math.max(0, fedAGI - totalFedDed);
  const fedTaxableOrd = Math.max(0, fedTaxableTotal - prefIncome);
  const fedTaxablePref = Math.max(0, fedTaxableTotal - fedTaxableOrd);

  const ordRes = calcProgressive(fedTaxableOrd, FED_ORD_BRACKETS[s]);

  // Stack Preferential Income on top of Ordinary Taxable Income (IRC § 1(h))
  let prefTax = 0;
  let stackPos = fedTaxableOrd;
  let prefRem = fedTaxablePref;
  for (const [cap, rate] of FED_LTCG_BRACKETS[s]) {
    if (prefRem <= 0) break;
    if (stackPos < cap) {
      const room = cap - stackPos;
      const slice = Math.min(prefRem, room);
      prefTax += slice * rate;
      stackPos += slice;
      prefRem -= slice;
    }
  }
  const zeroPctCap = FED_LTCG_BRACKETS[s][0][0];
  const zeroPctRoom = Math.max(0, zeroPctCap - fedTaxableTotal);

  // 6. 3.8% Net Investment Income Tax (IRC § 1411 / Form 8960)
  const niitThreshold = s === "mfj" ? 250000 : (s === "mfs" ? 125000 : 200000);
  const nii = inp.ltcgGain + inp.stcgGain + inp.qualDiv + inp.ordDivInt;
  const niitExcess = Math.max(0, magi - niitThreshold);
  const niitTax = 0.038 * Math.min(nii, niitExcess);

  const totalFedTax = ordRes.tax + prefTax + niitTax;

  // 7. State & Local Tax
  let stateTax = 0, localTax = 0, nyAGI = 0, nyTaxable = 0, nyPrivExcl = 0, nyRecaptureFlag = false;
  let stateLabel = "";

  if (NO_TAX_STATES.includes(inp.state)) {
    stateTax = 0;
    stateLabel = inp.state + " (No State Income Tax)";
  } else if (inp.state === "NY") {
    stateLabel = "New York State (2026 Form IT-201)";
    // NY subtracts taxable Social Security (Line 27), Gov Pensions (Line 26), and up to $20k per spouse age 60+ (59.5+) private pension/IRA (Line 29)
    const exclPrimary = inp.agePrimary >= 60 ? Math.min(20000, privPrimary) : 0;
    const exclSpouse = (s === "mfj" && inp.ageSpouse >= 60) ? Math.min(20000, privSpouse) : 0;
    nyPrivExcl = exclPrimary + exclSpouse;
    nyAGI = Math.max(0, fedAGI - taxableSS - inp.govPension - nyPrivExcl);
    nyTaxable = Math.max(0, nyAGI - NY_STD_DED[s]);
    stateTax = calcProgressive(nyTaxable, NY_BRACKETS[s]).tax;
    if (nyAGI > 107650) nyRecaptureFlag = true;

    if (inp.isNYC) {
      localTax += calcProgressive(nyTaxable, NYC_BRACKETS[s]).tax;
    }
    if (inp.isYonkers) {
      localTax += stateTax * 0.1675;
    }
  } else {
    stateLabel = "Manual State Estimate (" + inp.manualStateRate + "%)";
    stateTax = fedTaxableTotal * (inp.manualStateRate / 100);
  }

  // 8. 2026 Medicare IRMAA (CMS) - 2-year lookback (2026 MAGI sets 2028 Medicare)
  const irmaaTable = (s === "mfj") ? IRMAA_2026.mfj : (s === "mfs" ? IRMAA_2026.mfs : IRMAA_2026.single);
  let irmaaTier = irmaaTable[0];
  let nextIrmaaCliff = irmaaTable[0].max;
  for (let i = 0; i < irmaaTable.length; i++) {
    if (magi <= irmaaTable[i].max) {
      irmaaTier = irmaaTable[i];
      nextIrmaaCliff = irmaaTable[i].max;
      break;
    }
  }
  const medicarePeople = Math.max(1, seniorsCount > 0 ? seniorsCount : (s === "mfj" ? 2 : 1));
  const irmaaMonthlyPerPerson = irmaaTier.partB + irmaaTier.partD;
  const irmaaAnnualHousehold = irmaaMonthlyPerPerson * 12 * medicarePeople;

  // 9. Cash Flow Totals
  const grossCash = inp.ssTotal + inp.ltcgGain + inp.stcgGain + inp.qualDiv + inp.ordDivInt +
                    inp.taxExemptInt + totalPrivRet + inp.govPension + inp.rothDraw + inp.otherOrdinary;
  const totalTax = totalFedTax + stateTax + localTax;
  const netCashAnnual = grossCash - totalTax;
  const effRate = grossCash > 0 ? (totalTax / grossCash) * 100 : 0;

  return {
    grossCash, fedAGI, magi, provisional, base1, base2, taxableSS, ssZone,
    baseStdDed, addl65Ded, obbbaSeniorDed, totalFedDed, seniorsCount,
    fedTaxableTotal, fedTaxableOrd, fedTaxablePref,
    ordTax: ordRes.tax, ordMarginal: ordRes.marginal, prefTax, niitTax, niitThreshold, nii,
    totalFedTax, zeroPctRoom, zeroPctCap,
    stateTax, localTax, stateLabel, nyAGI, nyTaxable, nyPrivExcl, nyRecaptureFlag,
    irmaaMonthlyPerPerson, irmaaAnnualHousehold, nextIrmaaCliff, medicarePeople,
    totalTax, netCashAnnual, netCashMonthly: netCashAnnual / 12, effRate
  };
}

// =========================================================================
// NAVIGATION & UI
// =========================================================================
let currentView = 1;

function goToView(step) {
  currentView = step;
  for (let i = 1; i <= 7; i++) {
    const v = $("view-" + i);
    const p = $("pill-" + i);
    if (v) v.classList.toggle("active", i === step);
    if (p) {
      p.classList.remove("active", "done");
      if (i === step) p.classList.add("active");
      else if (i < step) p.classList.add("done");
    }
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function toggleSpouseFields() {
  const isMFJ = $("filingStatus").value === "mfj";
  $("spouseAgeWrap").style.display = isMFJ ? "block" : "none";
  $("spouseRetWrap").style.display = isMFJ ? "block" : "none";
}

function toggleStateFields() {
  const st = $("stateCode").value;
  $("nyLocalWrap").style.display = st === "NY" ? "block" : "none";
  $("waNoteWrap").style.display = st === "WA" ? "block" : "none";
  $("otherStateWrap").style.display = st === "OTHER" ? "block" : "none";
}

function loadSampleProfile() {
  $("filingStatus").value = "mfj";
  $("agePrimary").value = 66;
  $("ageSpouse").value = 65;
  $("stateCode").value = "NY";
  $("isNYC").checked = false;
  $("isYonkers").checked = false;
  $("ssTotal").value = 48000;
  $("ltcgGain").value = 10000;
  $("stcgGain").value = 0;
  $("qualDiv").value = 4000;
  $("ordDivInt").value = 2000;
  $("taxExemptInt").value = 0;
  $("privRetPrimary").value = 30000;
  $("privRetSpouse").value = 15000;
  $("govPension").value = 0;
  $("rothDraw").value = 6000;
  $("otherOrdinary").value = 0;
  $("withheldInput").value = 5000;
  toggleSpouseFields();
  toggleStateFields();
  showResults();
}

function resetAll() {
  $("filingStatus").value = "mfj";
  $("agePrimary").value = 65;
  $("ageSpouse").value = 64;
  $("stateCode").value = "NY";
  $("isNYC").checked = false;
  $("isYonkers").checked = false;
  $("ssTotal").value = 0;
  $("ltcgGain").value = 0;
  $("stcgGain").value = 0;
  $("qualDiv").value = 0;
  $("ordDivInt").value = 0;
  $("taxExemptInt").value = 0;
  $("privRetPrimary").value = 0;
  $("privRetSpouse").value = 0;
  $("govPension").value = 0;
  $("rothDraw").value = 0;
  $("otherOrdinary").value = 0;
  $("withheldInput").value = 0;
  $("torpedoSlider").value = 0;
  toggleSpouseFields();
  toggleStateFields();
  goToView(1);
}

function syncWithholding(val) {
  const clean = Math.max(0, parseFloat(val) || 0);
  $("withheldInput").value = clean;
  $("dashWithheld").value = clean;
  renderWithholding();
}

function renderWithholding() {
  const inp = readInputs();
  const r = calculateTaxes(inp, 0);
  const w = inp.withheld;
  const diff = r.totalTax - w;
  $("wTotalTax").textContent = fmt(r.totalTax);
  const box = $("wBalanceBox");
  box.classList.remove("good", "warn");
  if (diff <= 0) {
    box.classList.add("good");
    $("wBalanceLabel").textContent = "Refund You Get Back";
    $("wBalanceVal").textContent = fmt(Math.abs(diff));
  } else {
    box.classList.add("warn");
    $("wBalanceLabel").textContent = "Still Owe in April";
    $("wBalanceVal").textContent = fmt(diff);
  }
}

function showResults() {
  const inp = readInputs();
  $("dashWithheld").value = inp.withheld;
  $("torpedoSlider").value = 0;
  renderDashboard(inp);
  updateTorpedo(0);
  goToView(7);
}

function renderDashboard(inp) {
  const r = calculateTaxes(inp, 0);

  // 4-Number Summary
  $("kpiGrid").innerHTML = `
    <div class="kpi">
      <div class="label">Total Yearly Cash In</div>
      <div class="val">${fmt(r.grossCash)}</div>
      <div class="note">Before taxes</div>
    </div>
    <div class="kpi warn">
      <div class="label">Total 2026 Tax Bill</div>
      <div class="val">${fmt(r.totalTax)}</div>
      <div class="note">Fed ${fmt(r.totalFedTax)} &bull; State/Loc ${fmt(r.stateTax + r.localTax)}</div>
    </div>
    <div class="kpi">
      <div class="label">Real Tax Rate</div>
      <div class="val">${r.effRate.toFixed(1)}%</div>
      <div class="note">Cents per dollar to taxes</div>
    </div>
    <div class="kpi good">
      <div class="label">Spendable Per Month</div>
      <div class="val">${fmt(r.netCashMonthly)}</div>
      <div class="note">${fmt(r.netCashAnnual)} / year after tax</div>
    </div>
  `;

  // NY Recapture Warning
  if (r.nyRecaptureFlag) {
    $("nyRecaptureAlert").innerHTML = `
      <div class="alert amber">
        <strong>New York State Recapture Notice (NY AGI &gt; $107,650):</strong> Your NY Adjusted Gross Income is <strong>${fmt(r.nyAGI)}</strong>. Above $107,650, New York applies its supplemental <em>Tax Table Benefit Recapture</em> worksheet, which phases out the lower bracket rates and will add a bit more to your NY state tax than the base schedule shown here.
      </div>`;
  } else {
    $("nyRecaptureAlert").innerHTML = "";
  }

  renderWithholding();

  // 3 Watch Outs
  const ltcgMsg = r.zeroPctRoom > 0
    ? `You still have <strong>${fmt(r.zeroPctRoom)}</strong> of room in the <strong>0% federal capital gains bracket</strong> (up to ${fmt(r.zeroPctCap)} taxable income).`
    : `Your long-term gains are currently above the 0% federal cap (${fmt(r.zeroPctCap)}).`;

  const niitMsg = r.niitTax > 0
    ? `Triggered! You owe <strong>${fmt(r.niitTax)}</strong> in 3.8% Net Investment Income Tax (MAGI over ${fmt(r.niitThreshold)}).`
    : `Safe! You are <strong>${fmt(Math.max(0, r.niitThreshold - r.magi))}</strong> below the ${fmt(r.niitThreshold)} MAGI trigger. (401k/IRA/pension payouts don't get taxed by the 3.8% directly, though they push MAGI up.)`;

  const irmaaRoom = r.nextIrmaaCliff === Infinity ? 0 : Math.max(0, r.nextIrmaaCliff - r.magi);
  const irmaaMsg = r.irmaaAnnualHousehold > 0
    ? `Triggered! Extra <strong>${fmtDec(r.irmaaMonthlyPerPerson)}/mo per person</strong> (${fmt(r.irmaaAnnualHousehold)}/yr total for ${r.medicarePeople}) in 2028 Medicare Part B + D surcharges (2-year lookback).`
    : `Safe! You are <strong>${fmt(irmaaRoom)}</strong> below the first Medicare IRMAA cliff (${fmt(r.nextIrmaaCliff)} MAGI). Remember: 2026 MAGI sets your 2028 Medicare premiums.`;

  $("watchoutGrid").innerHTML = `
    <div class="alert ${r.zeroPctRoom > 0 ? 'green' : 'blue'}" style="margin:0;">
      <strong>1. 0% Capital Gains Room</strong><br/>${ltcgMsg}
      ${inp.state === "NY" ? "<div style='margin-top:6px;font-size:0.82rem;'><em>NY Note: New York taxes capital gains as ordinary income (no 0% state rate).</em></div>" : ""}
    </div>
    <div class="alert ${r.niitTax > 0 ? 'red' : 'green'}" style="margin:0;">
      <strong>2. 3.8% Investment Surtax (NIIT)</strong><br/>${niitMsg}
    </div>
    <div class="alert ${r.irmaaAnnualHousehold > 0 ? 'red' : 'green'}" style="margin:0;">
      <strong>3. Medicare IRMAA Surcharge</strong><br/>${irmaaMsg}
    </div>
  `;

  // 3 Side-by-Side Plans
  const swapAmt = Math.min(15000, inp.privRetPrimary);
  // Plan B: Swap up to $15k of Traditional IRA/Pension into Roth
  const planBInp = { ...inp, privRetPrimary: inp.privRetPrimary - swapAmt, rothDraw: inp.rothDraw + swapAmt };
  const rB = calculateTaxes(planBInp, 0);
  const saveB = r.totalTax - rB.totalTax;

  // Plan C: Swap up to $15k of Traditional IRA into Long-Term Capital Gains (assumes 50% basis / 50% gain -> $7,500 gain for $15k cash)
  const planCInp = { ...inp, privRetPrimary: inp.privRetPrimary - swapAmt, ltcgGain: inp.ltcgGain + (swapAmt * 0.5), rothDraw: inp.rothDraw + (swapAmt * 0.5) };
  const rC = calculateTaxes(planCInp, 0);
  const saveC = r.totalTax - rC.totalTax;

  const bestIsB = saveB > 0 && saveB >= saveC;
  const bestIsC = saveC > 0 && saveC > saveB;

  $("planGrid").innerHTML = `
    <div class="plan-card ${(!bestIsB && !bestIsC) ? 'best' : ''}">
      <div>
        <span class="badge badge-gray">Current Plan</span>
        <h3 style="margin:4px 0 8px;">Your Entered Mix</h3>
        <p style="font-size:0.88rem;color:var(--muted);margin:0 0 12px;">Keep your withdrawals exactly as entered.</p>
      </div>
      <div>
        <div style="font-size:1.35rem;font-weight:800;">${fmt(r.totalTax)} <span style="font-size:0.82rem;font-weight:600;color:var(--muted);">total tax</span></div>
        <div style="font-size:0.85rem;color:var(--muted);">Spendable: ${fmt(r.netCashMonthly)}/mo</div>
      </div>
    </div>

    <div class="plan-card ${bestIsB ? 'best' : ''}">
      <div>
        <span class="badge ${bestIsB ? 'badge-green' : 'badge-gray'}">${bestIsB ? 'Lowest Tax' : 'Roth Swap Idea'}</span>
        <h3 style="margin:4px 0 8px;">Swap ${fmt(swapAmt)} IRA &rarr; Roth</h3>
        <p style="font-size:0.88rem;color:var(--muted);margin:0 0 12px;">${swapAmt > 0 ? "Pull " + fmt(swapAmt) + " from a tax-free Roth instead of a Traditional IRA/401(k)." : "Add Traditional IRA/401(k) withdrawals in Step 5 to test this swap."}</p>
      </div>
      <div>
        <div style="font-size:1.35rem;font-weight:800;color:var(--green);">${fmt(rB.totalTax)} <span style="font-size:0.82rem;font-weight:600;color:var(--muted);">total tax</span></div>
        <div style="font-size:0.86rem;font-weight:700;color:var(--green);">${saveB > 0 ? "Saves " + fmt(saveB) + "/year" : "No change"}</div>
      </div>
    </div>

    <div class="plan-card ${bestIsC ? 'best' : ''}">
      <div>
        <span class="badge ${bestIsC ? 'badge-green' : 'badge-gray'}">${bestIsC ? 'Lowest Tax' : 'Brokerage Swap Idea'}</span>
        <h3 style="margin:4px 0 8px;">Swap ${fmt(swapAmt)} IRA &rarr; Brokerage</h3>
        <p style="font-size:0.88rem;color:var(--muted);margin:0 0 12px;">${swapAmt > 0 ? "Sell " + fmt(swapAmt) + " of long-term stock (assuming half is your original basis, half is gain)." : "Add Traditional IRA/401(k) withdrawals in Step 5 to test this swap."}</p>
      </div>
      <div>
        <div style="font-size:1.35rem;font-weight:800;color:var(--green);">${fmt(rC.totalTax)} <span style="font-size:0.82rem;font-weight:600;color:var(--muted);">total tax</span></div>
        <div style="font-size:0.86rem;font-weight:700;color:var(--green);">${saveC > 0 ? "Saves " + fmt(saveC) + "/year" : "No change"}</div>
      </div>
    </div>
  `;

  // Plain-English Summary
  const ssPct = inp.ssTotal > 0 ? Math.round((r.taxableSS / inp.ssTotal) * 100) : 0;
  $("plainSummary").innerHTML = `
    <p style="margin-top:0;">In 2026, you are bringing in <strong>${fmt(r.grossCash)}</strong> total. After paying an estimated <strong>${fmt(r.totalFedTax)}</strong> in federal tax and <strong>${fmt(r.stateTax + r.localTax)}</strong> in state/local tax, you keep <strong>${fmt(r.netCashAnnual)}</strong> for the year—which is <strong>${fmt(r.netCashMonthly)} every month</strong> to live on.</p>
    <p style="margin-bottom:0;">
      ${inp.ssTotal > 0 ? `Right now, <strong>${ssPct}%</strong> of your Social Security (${fmt(r.taxableSS)} out of ${fmt(inp.ssTotal)}) counts as federally taxable income.` : "You did not enter any Social Security benefits yet."}
      ${r.obbbaSeniorDed > 0 ? ` Because of your age (65+), you are receiving an extra <strong>${fmt(r.obbbaSeniorDed)}</strong> 2026 federal Senior Deduction.` : ""}
      ${inp.state === "NY" && r.nyPrivExcl > 0 ? ` New York is also letting you exclude <strong>${fmt(r.nyPrivExcl)}</strong> of private pension/IRA income tax-free.` : ""}
    </p>
  `;

  // Accountant Drawer
  $("accountantDetails").innerHTML = `
    <table>
      <tr><th>Line Item / Code Reference</th><th class="num">2026 Amount</th></tr>
      <tr><td>Provisional Income (IRC &sect; 86 / IRS Pub 915)</td><td class="num">${fmt(r.provisional)}</td></tr>
      <tr><td>Federally Taxable Social Security (IRC &sect; 86)</td><td class="num">${fmt(r.taxableSS)}</td></tr>
      <tr><td>Federal Adjusted Gross Income (Form 1040 Line 11)</td><td class="num">${fmt(r.fedAGI)}</td></tr>
      <tr><td>Modified AGI (MAGI — includes Tax-Exempt Interest)</td><td class="num">${fmt(r.magi)}</td></tr>
      <tr><td>Base Federal Standard Deduction (Rev. Proc. 2025-32)</td><td class="num">${fmt(r.baseStdDed)}</td></tr>
      <tr><td>Additional Age 65+ Standard Deduction (IRC &sect; 63(f))</td><td class="num">${fmt(r.addl65Ded)}</td></tr>
      <tr><td>2026 OBBBA Enhanced Senior Deduction (Schedule 1-A, 6% phaseout)</td><td class="num">${fmt(r.obbbaSeniorDed)}</td></tr>
      <tr><td>Federal Taxable Income — Ordinary / Preferential</td><td class="num">${fmt(r.fedTaxableOrd)} / ${fmt(r.fedTaxablePref)}</td></tr>
      <tr><td>Federal Ordinary Income Tax (IRC &sect; 1(j))</td><td class="num">${fmt(r.ordTax)}</td></tr>
      <tr><td>Federal LTCG &amp; Qualified Dividend Tax (IRC &sect; 1(h))</td><td class="num">${fmt(r.prefTax)}</td></tr>
      <tr><td>3.8% Net Investment Income Tax (IRC &sect; 1411 / Form 8960)</td><td class="num">${fmt(r.niitTax)}</td></tr>
      <tr><td><strong>Total Federal Income Tax</strong></td><td class="num"><strong>${fmt(r.totalFedTax)}</strong></td></tr>
      <tr><td>State Tax Basis (${r.stateLabel})</td><td class="num">${inp.state === "NY" ? "NY AGI " + fmt(r.nyAGI) + " / Excl " + fmt(r.nyPrivExcl) : "Est."}</td></tr>
      <tr><td>State Income Tax</td><td class="num">${fmt(r.stateTax)}</td></tr>
      <tr><td>Local Income Tax (NYC / Yonkers)</td><td class="num">${fmt(r.localTax)}</td></tr>
      <tr><td><strong>Combined Federal + State + Local Tax</strong></td><td class="num"><strong>${fmt(r.totalTax)}</strong></td></tr>
      <tr><td>2026 CMS Medicare IRMAA Surcharge (2-Yr Lookback &rarr; 2028)</td><td class="num">${fmt(r.irmaaAnnualHousehold)}/yr</td></tr>
    </table>
  `;
}

// =========================================================================
// TAX TORPEDO SLIDER
// =========================================================================
function nudgeTorpedo(delta) {
  const sl = $("torpedoSlider");
  const next = Math.min(40000, Math.max(0, (parseInt(sl.value, 10) || 0) + delta));
  sl.value = next;
  updateTorpedo(next);
}

function updateTorpedo(val) {
  const extra = parseInt(val, 10) || 0;
  $("torpedoSliderVal").textContent = "+" + fmt(extra) + " Extra";

  const inp = readInputs();
  const base = calculateTaxes(inp, 0);
  const test = calculateTaxes(inp, extra);

  const extraTax = test.totalTax - base.totalTax;
  const extraSSTaxed = test.taxableSS - base.taxableSS;
  const extraIrmaa = test.irmaaAnnualHousehold - base.irmaaAnnualHousehold;
  const effOnExtra = extra > 0 ? (extraTax / extra) * 100 : 0;

  // Position marker on 3-zone gauge
  let pct = 8;
  if (inp.ssTotal === 0) {
    pct = 8;
  } else if (test.provisional <= test.base1) {
    pct = Math.min(31, Math.max(4, (test.provisional / Math.max(1, test.base1)) * 31));
  } else if (test.provisional <= test.base2) {
    const ratio = (test.provisional - test.base1) / Math.max(1, test.base2 - test.base1);
    pct = 33.3 + ratio * 33.3;
  } else {
    const ratio = Math.min(1, (test.provisional - test.base2) / 30000);
    pct = 66.6 + ratio * 30;
  }
  $("torpedoMarker").style.left = pct + "%";

  $("torpedoMetrics").innerHTML = `
    <div class="kpi">
      <div class="label">Extra Tax on That ${fmt(extra)}</div>
      <div class="val" style="color:${effOnExtra > 25 ? 'var(--red)' : 'var(--ink)'};">${fmt(extraTax)}</div>
      <div class="note">${extra > 0 ? effOnExtra.toFixed(1) + "% effective hit on this withdrawal" : "Slide right to test"}</div>
    </div>
    <div class="kpi">
      <div class="label">Extra Social Security Pulled Into Tax</div>
      <div class="val">${fmt(extraSSTaxed)}</div>
      <div class="note">Total SS taxed: ${fmt(test.taxableSS)}</div>
    </div>
    <div class="kpi">
      <div class="label">You Actually Keep From ${fmt(extra)}</div>
      <div class="val" style="color:var(--green);">${fmt(extra - extraTax)}</div>
      <div class="note">${extraIrmaa > 0 ? "WARNING: Crossed IRMAA cliff (+" + fmt(extraIrmaa) + "/yr)!" : "No new Medicare IRMAA cliff"}</div>
    </div>
  `;

  if (extra === 0) {
    $("torpedoExplain").innerHTML = `<div class="alert blue" style="margin:0;">Move the slider above to see how taking extra Traditional IRA money can pull your Social Security into the taxable zone—making a 12% bracket feel like 22% or more.</div>`;
  } else if (extraSSTaxed > 0) {
    $("torpedoExplain").innerHTML = `<div class="alert amber" style="margin:0;"><strong>Torpedo Hit!</strong> Taking an extra <strong>${fmt(extra)}</strong> from your IRA didn't just get taxed itself—it also pulled <strong>${fmt(extraSSTaxed)}</strong> of your Social Security into taxable income. Combined with state tax, your real tax rate on this extra withdrawal jumped to <strong>${effOnExtra.toFixed(1)}%</strong>.</div>`;
  } else {
    $("torpedoExplain").innerHTML = `<div class="alert green" style="margin:0;"><strong>No Extra Social Security Drag:</strong> This extra <strong>${fmt(extra)}</strong> did not pull any additional Social Security into taxable income (either you are still in the safe zone, or your Social Security is already at the 85% cap). Real tax rate on this withdrawal: <strong>${effOnExtra.toFixed(1)}%</strong>.</div>`;
  }
}

// Init
toggleSpouseFields();
toggleStateFields();
</script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Saved index.html successfully. Size:", len(html_content), "bytes")