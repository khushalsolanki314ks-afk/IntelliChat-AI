"""
CapitalAI - Comprehensive Finance Knowledge Base
This module contains the complete financial knowledge base for RAG retrieval
"""

FINANCE_KNOWLEDGE_BASE = {
    "investment_basics": {
        "stocks": """
STOCKS & EQUITY INVESTING
Definition: Ownership shares in a publicly traded company
Key Concepts:
- Share Price: Current market value of one share
- Market Cap: Total value (Share Price × Total Shares)
- Dividend: Cash payments to shareholders from company profits
- P/E Ratio: Price divided by Earnings per Share, shows valuation
- Earnings Per Share (EPS): Net income divided by shares outstanding

Types of Stocks:
1. Blue Chip: Large, established, stable companies (Apple, Microsoft, Google)
2. Growth Stocks: Companies expected to grow faster than market average
3. Value Stocks: Underpriced stocks trading below intrinsic value
4. Dividend Stocks: Companies paying regular dividends
5. Penny Stocks: Low-priced, high-risk stocks under $5

Stock Market Indices:
- S&P 500: 500 largest US companies
- Nasdaq: Technology-heavy index
- Dow Jones: 30 large US companies
- Sensex (India): 30 largest Indian companies
- Nifty (India): 50 largest Indian companies

Investment Strategies:
- Long-term investing: Hold stocks for years
- Value investing: Buy undervalued stocks (Warren Buffett style)
- Growth investing: Buy high-growth companies
- Dividend investing: Focus on dividend yields
- Dollar-cost averaging: Invest fixed amount regularly

Risk Factors:
- Market risk: Overall market movements
- Company risk: Individual company performance
- Sector risk: Industry-specific challenges
- Liquidity risk: Difficulty selling quickly
- Currency risk: Foreign exchange fluctuations

How to Start:
1. Open brokerage account (Zerodha, Fidelity, Interactive Brokers)
2. Research companies and sectors
3. Start with index funds or ETFs for diversification
4. Build portfolio gradually
5. Monitor and rebalance regularly
""",
        "bonds": """
BONDS & FIXED INCOME
Definition: Debt instruments where you lend money to borrower for fixed returns

Bond Types:
1. Government Bonds: Issued by national government (safest, lower returns)
2. Corporate Bonds: Issued by companies (higher yield, higher risk)
3. Municipal Bonds: Issued by state/local governments (tax advantages)
4. Savings Bonds: Government-backed bonds for retail investors
5. High-Yield Bonds: Risky bonds offering higher returns

Key Terms:
- Face Value: Amount borrowed (typically $1,000)
- Coupon Rate: Annual interest percentage
- Maturity: When bond repayment occurs
- Yield: Total return considering price and interest
- Duration: Measure of bond price sensitivity

Bond Ratings (Moody's/S&P):
- AAA/Aaa: Highest quality, lowest risk
- BBB/Baa: Investment grade
- BB/Ba: Speculative, higher risk
- C/C: High default risk
- D: In default

Advantages:
- Predictable income stream
- Lower volatility than stocks
- Capital preservation
- Portfolio stability
- Tax benefits (municipal bonds)

Risks:
- Interest rate risk: Bond prices fall when rates rise
- Credit risk: Issuer defaults on payment
- Inflation risk: Returns don't keep pace with inflation
- Liquidity risk: Difficulty selling before maturity

Bond vs Stock Allocation:
- Age 20-30: 10-20% bonds, 80-90% stocks
- Age 40-50: 30-40% bonds, 60-70% stocks
- Age 60+: 50-70% bonds, 30-50% stocks
""",
        "mutual_funds": """
MUTUAL FUNDS & ETFs
Definition: Pooled investment vehicles managed by professionals

Mutual Funds:
- Actively managed by fund managers
- Aim to beat market benchmarks
- Higher fees (1-2% annually)
- Valuation once daily (after market close)
- Best for: Hands-off investors wanting professional management

Exchange-Traded Funds (ETFs):
- Passively track market indices
- Lower fees (0.05-0.50% annually)
- Trade throughout the day like stocks
- Tax efficient
- Best for: Cost-conscious, hands-on investors

Fund Categories:
1. Equity Funds: Growth-focused investments in stocks
2. Debt Funds: Fixed income, lower volatility
3. Balanced Funds: Mix of stocks and bonds
4. Sector Funds: Focused on specific industries
5. Index Funds: Track market benchmarks (S&P 500, Sensex)
6. Money Market Funds: Short-term, very safe

Key Metrics:
- NAV (Net Asset Value): Price per fund unit
- Expense Ratio: Annual management fee
- Alpha: Excess return vs benchmark
- Beta: Volatility compared to market
- Sharpe Ratio: Risk-adjusted return

How to Invest:
1. Define goals and risk tolerance
2. Research funds using Morningstar, Value Research
3. Check expense ratios and track records
4. Use systematic investment plans (SIP)
5. Review quarterly and rebalance yearly

Top Fund Families:
- Vanguard: Low-cost index funds
- Fidelity: Diverse fund selection
- ICICI Prudential: Indian market leader
- HDFC Mutual Fund: Indian large-cap focus
""",
        "real_estate": """
REAL ESTATE INVESTING
Definition: Investment in property for income and appreciation

Property Types:
1. Residential: Houses, apartments, condos
2. Commercial: Office buildings, retail spaces
3. Industrial: Warehouses, factories
4. Agricultural: Farmland, orchards
5. Mixed-use: Combination properties

Investment Methods:
1. Direct Ownership: Buy and hold property
2. REITs: Real Estate Investment Trusts (stock-like)
3. Mortgages: Lend money secured by property
4. Real Estate Crowdfunding: Pool investments

Advantages:
- Leverage: Use mortgage to control large asset
- Rental income: Monthly cash flow
- Appreciation: Property value growth
- Tax deductions: Mortgage interest, depreciation
- Inflation hedge: Property values rise with inflation

Key Metrics:
- Cap Rate: Net Operating Income / Property Value
- Cash-on-Cash Return: Annual cash flow / Cash invested
- Price-to-Rent Ratio: Property price / Annual rent
- Loan-to-Value: Mortgage amount / Property value
- Return on Equity: Annual profit / Equity invested

Property Analysis:
1. Location: Neighborhood growth, schools, jobs
2. Market Conditions: Buyer/seller market, appreciation trend
3. Comparable Sales: Similar properties sold recently
4. Cash Flow: Rental income vs expenses
5. ROI: Expected return vs risk

Risks:
- Liquidity: Takes months to sell property
- Maintenance: Unexpected repairs
- Tenant risk: Non-paying or problem tenants
- Market risk: Property values decline
- Leverage risk: Can lose more than invested

Tax Benefits:
- Mortgage interest deduction
- Depreciation deduction
- 1031 exchange: Defer capital gains tax
- Passive loss limitations
- Depreciation recapture at sale

REITs Advantages:
- Liquidity: Easy to buy/sell
- Professional management
- Diversification
- Lower capital requirement
- Regular distributions
- No tenant management
""",
    },
    "banking_financial_products": {
        "bank_accounts": """
BANK ACCOUNTS & DEPOSITS
Types of Accounts:

1. Savings Account:
   - Regular interest on deposits (2-4% APY)
   - Limited withdrawals (often 3-4 per month)
   - FDIC insured up to $250,000
   - Best for: Emergency fund, cash reserves
   - Typical balance: $1,000-$10,000

2. Checking Account:
   - No or low interest
   - Unlimited transactions
   - Comes with debit card and checks
   - Monthly fees (often waived)
   - Best for: Daily spending, bill payments

3. Money Market Account:
   - Higher interest (3-5% APY)
   - Limited check writing
   - Minimum balance required ($2,500-$25,000)
   - Best for: Building wealth with stability

4. Certificates of Deposit (CDs):
   - Fixed term (3 months to 5 years)
   - Higher interest rates (4-5% APY)
   - Early withdrawal penalties
   - FDIC insured
   - Best for: Goal-based saving

5. High-Yield Savings (Online Banks):
   - 4-5% APY (higher than traditional)
   - FDIC insured
   - Lower fees
   - Fewer branches
   - Examples: Marcus, Ally, Wealthfront

Deposit Insurance:
- FDIC: Insures up to $250,000 per account per bank
- NCUA: Insures credit union accounts
- Multiple accounts increase coverage

Tips for Selection:
1. Compare interest rates
2. Check for maintenance fees
3. Minimum balance requirements
4. ATM network availability
5. Online banking features
6. Mobile app quality
""",
        "credit_cards": """
CREDIT CARDS & CREDIT SCORES
How Credit Cards Work:
- Grace period: 21-55 days before interest accrues
- APR: Annual interest rate (15-25% for most cards)
- Credit limit: Maximum you can borrow
- Minimum payment: Usually 1-3% of balance
- Statement closing date: When billing cycle ends

Card Types:
1. Rewards Cards: Cashback or points on purchases
2. Travel Cards: Points redeemable for travel
3. Balance Transfer: Low APR for transferred balances
4. Secured Cards: Require deposit, for building credit
5. Business Cards: Features for business expenses
6. Premium Cards: High annual fee ($450-$550), premium benefits

Building Rewards:
- Cashback: 1-5% back on purchases
- Points: Redeemable for merchandise
- Miles: For airline and travel programs
- Sign-up bonuses: $200-$500 value for new cardholders

Credit Score Factors (300-850):
- 35%: Payment history (on-time payments)
- 30%: Credit utilization (balance vs limit)
- 15%: Credit age (how long accounts open)
- 10%: Credit mix (cards, loans, mortgages)
- 10%: New credit inquiries

Credit Score Ranges:
- 750+: Excellent (best rates)
- 700-749: Good (favorable rates)
- 650-699: Fair (higher rates)
- 600-649: Poor (very high rates)
- Below 600: Very poor (limited access)

Building Good Credit:
1. Always pay on time (most important)
2. Keep balances low (below 30% utilization)
3. Don't close old accounts
4. Diversify credit types
5. Check credit report annually
6. Dispute errors immediately

Avoiding Debt Trap:
- Only charge what you can pay off
- Set up automatic payments
- Use 0% promo periods strategically
- Understand true cost with interest
- Avoid minimum-only payments
- Never use for cash advances (high fees)

Smart Usage:
- Get rewards while paying in full
- Use different cards for different rewards
- Leverage sign-up bonuses
- Organize multiple cards strategically
- Monitor for fraud
""",
        "mortgages": """
MORTGAGES & HOME LOANS
Definition: Secured loan for purchasing real estate

Mortgage Types:
1. Fixed-Rate: Interest rate stays same (15, 20, 30 years)
   - Predictable payments
   - Protection from rate increases
   - Currently 6-7%

2. Adjustable-Rate (ARM): Rate varies after fixed period
   - Lower initial rate (3-5%)
   - Rate adjusts annually after fixed period
   - Risk: Payments increase significantly

3. FHA Loans: Government-backed, easier qualification
   - Down payment: 3.5-10%
   - Lower credit score accepted (580+)
   - Mortgage insurance required

4. VA Loans: For military veterans
   - No down payment required
   - No mortgage insurance
   - Competitive rates

5. USDA Loans: For rural properties
   - No down payment
   - Lower rates
   - Income limits apply

Key Mortgage Terms:
- Principal: Amount borrowed
- Interest: Lender's cost for borrowing
- Down Payment: Initial cash (3-20%)
- PMI: Private Mortgage Insurance (if down payment <20%)
- APR: True cost including fees
- Points: Prepaid interest (1 point = 1% of loan)

Mortgage Process:
1. Get pre-approval (credit check, income verification)
2. Find property and make offer
3. Get appraisal (property value assessment)
4. Underwriting (verify documentation)
5. Final walkthrough and closing
6. Fund loan and receive keys

Mortgage Calculations:
- Debt-to-Income Ratio: Total debt payments / Gross income (should be <43%)
- Home Affordability: Income × 28% (safe monthly payment)
- Loan Amount: Home price - Down payment

Example:
- Home price: $300,000
- Down payment (20%): $60,000
- Loan amount: $240,000
- 6% rate, 30 years
- Monthly payment: ~$1,439

Refinancing:
- Lower rate environment
- Shorter loan term
- Access home equity
- Change loan type (ARM to fixed)
- Break-even point: When savings exceed costs

Tips:
- Larger down payment = better rate
- Improve credit score before applying
- Get pre-approval first
- Compare multiple lenders
- Negotiate closing costs
- Understand all fees
""",
        "loans_personal": """
PERSONAL LOANS & DEBT
Types of Personal Loans:

1. Unsecured Personal Loans:
   - No collateral required
   - Interest rates: 5-36% APR
   - Term: 2-7 years
   - Uses: Debt consolidation, medical, vacation

2. Secured Personal Loans:
   - Backed by collateral (savings, vehicle)
   - Lower rates (5-15% APR)
   - Higher approval odds
   - Risk: Lose collateral if defaulted

3. Payday Loans (AVOID):
   - Short-term, small amount
   - Extremely high rates (400%+ APR)
   - Predatory lending practice
   - Debt trap cycle

4. Auto Loans:
   - Car is collateral
   - Rates: 4-10% APR
   - Terms: 3-7 years
   - Gap insurance available

5. Student Loans:
   - Federal: 5-8% fixed, flexible repayment
   - Private: 3-14% fixed or variable
   - Income-driven repayment options
   - Public service forgiveness programs

Debt Management:
- Track all debts (amount, rate, payment)
- List by interest rate (highest first)
- Pay minimums on all
- Extra payments on highest rate

Debt Payoff Strategies:
1. Avalanche method: Highest interest first
2. Snowball method: Smallest balance first
3. Consolidation: Combine into single lower-rate loan
4. Refinancing: Get better rate on existing loan

Credit Utilization Management:
- Ideal: 0-10% of credit limit
- Acceptable: 10-30%
- Problematic: 30%+
- Benefits of low utilization: Better credit score, lower rates

Avoiding Predatory Lending:
- Compare APRs across lenders
- Avoid upfront fees
- Don't accept initial high rate
- Read all terms carefully
- Avoid guaranteed approval
- Use established banks/credit unions
""",
    },
    "taxation_financial_planning": {
        "income_tax": """
INCOME TAX BASICS
Tax Brackets (US 2024 Example):
Single Filer:
- 10%: $0-$11,000
- 12%: $11,001-$44,725
- 22%: $44,726-$95,375
- 24%: $95,376-$182,100
- 32%: $182,101-$231,250
- 35%: $231,251-$578,125
- 37%: $578,126+

Tax Deductions:
- Standard deduction: $13,850 (single), $27,700 (married)
- Itemized deductions: Mortgage interest, charity, medical
- Educator expense: $300 for teachers
- Student loan interest: Up to $2,500

Tax Credits (More Valuable Than Deductions):
- Child Tax Credit: $2,000 per child
- Earned Income Credit: Up to $3,600 for low income
- Education Credits: $2,500 (American Opportunity)
- Saver's Credit: For retirement contributions
- Electric Vehicle Credit: Up to $7,500

Tax-Advantaged Accounts:
1. 401(k): Employer-sponsored retirement (2024 limit: $23,500)
2. IRA: Individual Retirement Account ($7,000 limit)
3. HSA: Health Savings Account ($4,150 limit)
4. 529: Education savings (state tax benefits)
5. 403(b): Non-profit retirement plan

Capital Gains Taxes:
- Short-term (held <1 year): Taxed as income (10-37%)
- Long-term (held >1 year): 0%, 15%, or 20% rates
- Net loss carryforward: Up to $3,000 per year

Tax-Loss Harvesting:
- Sell losing investments to offset gains
- Can deduct up to $3,000 of losses vs income
- Carry forward unused losses indefinitely
- Avoid wash sale (repurchase within 30 days)

Filing Tips:
1. Gather all documents (W-2s, 1099s, receipts)
2. Choose standard or itemized deduction
3. Account for dependent changes
4. Update withholding if needed
5. Consider estimated taxes if self-employed
6. File before deadline (April 15)
7. Keep records 3-7 years

Self-Employment Tax:
- Both employer/employee Social Security (15.3%)
- Deductible business expenses reduce taxable income
- Quarterly estimated taxes
- Home office deduction available
- Vehicle mileage deduction ($0.67 per mile)
""",
        "retirement_planning": """
RETIREMENT PLANNING & SAVINGS
Retirement Accounts:

1. 401(k) - Employer Sponsored:
   - 2024 contribution limit: $23,500
   - Employer matching: Common 3-6% match
   - Access: Age 59.5 (penalty before)
   - Withdrawal required: Age 73 (RMD)
   - Tax: Traditional (deferred tax) or Roth (tax-free)

2. IRA - Individual Retirement Account:
   - Traditional IRA: $7,000 limit, tax-deductible
   - Roth IRA: $7,000 limit, tax-free growth
   - Income limits: Roth phased out at high income
   - Catch-up: Additional $1,000 if 50+
   - Withdrawal: Tax-free after 59.5

3. SEP IRA - Self-Employed:
   - Contribution: 25% of income, up to $69,000
   - Easy administration
   - Best for: Solo entrepreneurs, small business

4. Solo 401(k):
   - For self-employed individuals
   - Limit: $69,000 (2024)
   - Employee + employer contribution
   - Loan options available

Retirement Savings Rules:
- 4% withdrawal rule: Safe annual withdrawal rate
- 25x rule: Need 25× annual expenses saved
- Examples:
  - $40,000 annual need = $1,000,000 needed
  - $60,000 annual need = $1,500,000 needed

Retirement Age Considerations:
- Social Security: Earliest at 62 (reduced), full at 67, max at 70
- Medicare: Starts at 65
- RMDs: Required Minimum Distributions at 73
- Life expectancy: Plan for 25-30 year retirement

Retirement Income Sources:
1. Social Security: ~40% of pre-retirement income
2. Employer pension: Company-provided (becoming rare)
3. Personal retirement accounts: 401(k), IRA
4. Taxable investments: Brokerage accounts
5. Rental/side income: Additional income streams
6. Annuities: Guaranteed monthly income

Contribution Strategy:
1. Maximize employer match (free money)
2. Maximize 401(k) ($23,500)
3. Max out IRA ($7,000)
4. Taxable brokerage account
5. HSA (triple tax advantage)

Tax-Efficient Withdrawal:
1. Taxable accounts first (capital losses)
2. Traditional IRA/401(k) (income tax due)
3. Roth IRA last (tax-free growth preserved)
""",
        "insurance_protection": """
INSURANCE & RISK MANAGEMENT
Types of Insurance:

1. Health Insurance:
   - Deductible: Amount you pay before coverage
   - Copay: Fixed amount per visit
   - Coinsurance: Percentage you pay
   - Networks: In-network vs out-of-network
   - ACA: Affordable Care Act for uninsured

2. Life Insurance:
   
   Term Life (Pure Insurance):
   - 10, 20, or 30-year terms
   - Coverage: $250,000-$2,000,000
   - Cost: Cheap ($20-$50/month)
   - Best for: Young families
   
   Permanent Life:
   - Whole life: Guaranteed, high cost
   - Universal life: Flexible, variable cost
   - Variable life: Investment-linked
   - Best for: Legacy planning, cash value needs
   
   Calculation:
   - Coverage need: 5-10× annual income
   - Example: $50,000 income = $250,000-$500,000 coverage

3. Disability Insurance:
   - Replaces income if unable to work
   - Short-term: 90 days-2 years
   - Long-term: Until age 65
   - Coverage: 50-70% of income
   - Cost: $25-$100/month

4. Homeowners Insurance:
   - Dwelling: House structure
   - Personal property: Contents inside
   - Liability: Lawsuit protection
   - Deductible: Typically $500-$2,500
   - Cost: $1,200-$2,000/year

5. Auto Insurance:
   - Liability: Damage caused to others
   - Collision: Your car damage
   - Comprehensive: Theft, weather, animals
   - Uninsured motorist: Hit by uninsured driver
   - Cost: $1,000-$2,000/year

6. Umbrella Insurance:
   - Extra liability coverage
   - Above homeowner/auto policy limits
   - $1M-$5M coverage
   - Cost: $150-$300/year
   - Critical for high net worth individuals

Insurance Needs by Life Stage:
- Young Single: Health, disability, auto
- Young Married: Life, health, home/auto
- Family with Kids: Life, health, disability, home/auto
- Pre-Retirement: Adequate life, health, home/auto
- Retirement: Health (Medicare), supplement, home/auto

Shopping Tips:
1. Get multiple quotes (at least 3)
2. Compare coverage limits, not just price
3. Ask about discounts
4. Review annually
5. Consolidate for bundle discounts
""",
    },
    "investment_strategies": {
        "portfolio_allocation": """
PORTFOLIO ALLOCATION & DIVERSIFICATION
Asset Allocation Strategies:

Age-Based Model:
- Age 25: 90% stocks, 10% bonds
- Age 35: 80% stocks, 20% bonds
- Age 45: 70% stocks, 30% bonds
- Age 55: 60% stocks, 40% bonds
- Age 65: 50% stocks, 50% bonds
- Age 75: 40% stocks, 60% bonds

Risk-Based Model:
Aggressive (High Risk, Growth):
- Stocks: 100%
- Bonds: 0%
- Returns: 8-10% annually
- Best for: Young investors, long time horizon

Growth (Moderate-High Risk):
- Stocks: 80%
- Bonds: 20%
- Returns: 7-8% annually
- Best for: Age 25-40

Balanced (Moderate Risk):
- Stocks: 60%
- Bonds: 40%
- Returns: 5-6% annually
- Best for: Age 40-55

Conservative (Low Risk):
- Stocks: 40%
- Bonds: 60%
- Returns: 3-4% annually
- Best for: Age 55+, risk averse

Capital Allocation:
1. Emergency Fund: 3-6 months expenses (savings account)
2. Near-term Goals (0-3 years): Bonds, money market
3. Mid-term Goals (3-10 years): Balanced allocation
4. Long-term (10+ years): Growth-oriented stocks

Diversification Benefits:
- Asset class: Stocks, bonds, real estate, cash
- Geography: US, international, emerging markets
- Sector: Technology, finance, healthcare, energy
- Market cap: Large-cap, mid-cap, small-cap
- Risk reduction: Lower overall volatility
- Returns: Don't miss big moves

Example Diversified Portfolio:
$100,000 Portfolio (Age 35, Growth):
- US Large-Cap (40%): $40,000 (VOO, SPY)
- US Mid/Small-Cap (10%): $10,000 (VXF)
- International (15%): $15,000 (VXUS, VTIAX)
- Bonds (25%): $25,000 (BND, AGG)
- Real Estate (5%): $5,000 (VNQ, REET)
- Alternatives (5%): $5,000 (Gold, commodities)

Rebalancing:
- Check quarterly or semi-annually
- Rebalance when allocation drifts >5%
- Sell winners, buy losers (buy low)
- Tax-loss harvest when possible
- Use new contributions to rebalance
""",
        "dollar_cost_averaging": """
DOLLAR-COST AVERAGING (DCA)
Definition: Investing fixed amount at regular intervals

How It Works:
- Invest same amount weekly, monthly, quarterly
- Regardless of market price
- Accumulate more shares when prices low
- Fewer shares when prices high
- Average cost per share lower than random timing

Example Over 12 Months:
Investing $1,000 monthly:

Month | Price | Shares Bought | Total Invested
1     | $100  | 10.0          | $1,000
2     | $95   | 10.5          | $2,000
3     | $90   | 11.1          | $3,000
4     | $85   | 11.8          | $4,000
5     | $80   | 12.5          | $5,000
6     | $85   | 11.8          | $6,000
7     | $90   | 11.1          | $7,000
8     | $95   | 10.5          | $8,000
9     | $100  | 10.0          | $9,000
10    | $110  | 9.1           | $10,000
11    | $115  | 8.7           | $11,000
12    | $120  | 8.3           | $12,000

Total Shares: 124.4
Average Price: $96.50
Average Cost Per Share: $96.40
Final Value @ $120: $14,928
Gain: $2,928 (24.4%)

Advantages:
- Removes emotion from investing
- Disciplines regular investing
- Works in bull and bear markets
- Reduces timing risk
- Less stress, simpler approach
- Automatic via payroll or ACH

Best for:
- Retirement accounts (401k, IRA)
- Mutual fund investing
- ETF investing
- Stock accumulation
- Beginners starting out
- Long-term wealth building

Implementation:
1. 401(k): Automatic from payroll
2. Brokerages: Set up automatic transfers
3. Dividend reinvestment: DRIP programs
4. Mutual funds: Payroll deductions
5. ETFs: Monthly purchases

Disadvantages:
- Market downturns: Dollar amounts stay same
- Miss lump sum opportunities
- More transaction fees (mitigated with ETFs)
""",
        "value_growth_investing": """
VALUE vs GROWTH INVESTING
Value Investing:
Definition: Buy undervalued stocks trading below intrinsic value
Key Thinkers: Benjamin Graham, Warren Buffett

Characteristics:
- Low P/E ratio (cheaper than market)
- High dividend yield
- Established companies
- Slower growth
- Examples: Banks, utilities, industrials

Valuation Metrics:
- P/E Ratio: Price/Earnings (low = value)
- P/B Ratio: Price/Book value
- Dividend Yield: Annual dividend/Stock price
- Free Cash Flow: Cash available to owners
- ROE: Return on Equity (profitability)

Warren Buffett's Principles:
1. Margin of safety: Buy 20-30% below intrinsic value
2. Competitive advantage: Durable moat
3. Management quality: Trustworthy, capable
4. Financial strength: Strong balance sheet
5. Understanding: Only invest in understandable businesses
6. Long-term: Hold for decades

Value Stock Examples:
- JPMorgan Chase (Banking)
- Coca-Cola (Consumer staples)
- Ford (Automotive)
- Verizon (Telecom)
- Bank of America (Banking)

Growth Investing:
Definition: Buy companies with high growth potential

Characteristics:
- High earnings growth rate
- Low or no dividends
- Higher valuations
- Technology, biotech focus
- Reinvest profits for expansion

Growth Metrics:
- EPS Growth: Earnings growth rate
- Revenue Growth: Sales increasing fast
- PEG Ratio: P/E divided by growth rate
- Market Share Gains: Competitive position
- New Products: Future revenue streams

Growth Stock Examples:
- Tesla (Electric vehicles)
- Amazon (e-commerce, cloud)
- Meta (Social media, AI)
- Nvidia (AI chips)
- Moderna (Biotech)

Performance Cycles:
- Value outperforms in: Downturns, high rates, mature market
- Growth outperforms in: Expansions, low rates, innovation
- 10-year average: Similar returns (~10%)
- Cycle varies: 3-7 years between outperformance

Blended Approach:
- Combine both for diversification
- GARP: Growth at Reasonable Price
- Monitor valuations
- Rebalance between styles
- Adjust allocation based on market conditions
""",
    },
    "cryptocurrency_blockchain": {
        "crypto_basics": """
CRYPTOCURRENCY & BLOCKCHAIN
What is Cryptocurrency:
- Digital currency using cryptography
- Decentralized (no central bank control)
- Immutable transaction record
- Pseudonymous (privacy-focused)
- Peer-to-peer transactions

Bitcoin (BTC):
- Created: 2009 by Satoshi Nakamoto
- Supply: 21 million maximum (scarce)
- Current price: ~$43,000 (2024)
- Use case: Store of value, payment
- Volatility: High (20-30% swings)
- Halving: Every 4 years, reduces new supply

Ethereum (ETH):
- Created: 2015 by Vitalik Buterin
- Supply: Unlimited (inflationary)
- Current price: ~$2,300 (2024)
- Use case: Smart contracts, dApps
- Innovation: Programmable blockchain
- Gas fees: Cost to execute transactions

Other Major Coins:
- Solana: Fast, low cost
- Polkadot: Multi-chain ecosystem
- Cardano: Academic approach
- Ripple (XRP): Cross-border payments
- Litecoin: Faster Bitcoin alternative
- Stablecoins: Tethered to fiat currency

Blockchain Technology:
- Distributed ledger: Shared across network
- Consensus mechanism: Validate transactions
- Proof of Work: Solve puzzles (Bitcoin)
- Proof of Stake: Validators own currency
- Smart contracts: Automatic agreements

Security Considerations:
- Wallets: Software (hot) or hardware (cold)
- Private keys: Never share, fund access
- Exchange risk: Keep off exchanges long-term
- Scams: Fake coins, Ponzi schemes
- Tax reporting: Gains taxable as property

Risks:
- Extreme volatility (80% drops possible)
- Regulatory uncertainty
- Technology risk (bugs, hacks)
- Liquidity risk (hard to sell quickly)
- Pyramid scheme concerns
- Environmental impact (mining)

Investment Approach:
1. Understand the technology
2. Small allocation (5-10% max)
3. Only money you can afford to lose
4. Long-term horizon (5+ years)
5. Don't borrow to invest
6. Diversify across multiple coins
7. Use hardware wallets for security

Current Market Status:
- Market cap: ~$1.3 trillion (2024)
- Bitcoin dominance: ~50%
- Institutional adoption: Increasing
- Regulatory clarity: Improving
- Mainstream acceptance: Growing
""",
        "defi_trading": """
DECENTRALIZED FINANCE (DeFi) & TRADING
DeFi Concept:
- Financial services without banks
- Smart contracts manage funds
- Transparent, auditable code
- 24/7 operation
- Often higher yields (higher risk)

DeFi Products:

1. Lending/Borrowing:
   - Supply: Earn interest on deposits
   - Borrow: Use crypto as collateral
   - Yields: 2-20% depending on coin
   - Risk: Liquidation if price drops
   - Examples: Aave, Compound, Curve

2. Decentralized Exchanges (DEXs):
   - Automated Market Makers (AMMs)
   - Trade directly from wallet
   - Low fees (0.25-0.30%)
   - Higher slippage on large trades
   - Examples: Uniswap, SushiSwap, PancakeSwap

3. Liquidity Pools:
   - Deposit two tokens as trading pair
   - Earn fees from traders
   - Impermanent loss risk
   - Yields: 5-100%+ (correlation dependent)
   - Example: ETH/USDC 0.3% fee pool

4. Staking:
   - Lock tokens to secure network
   - Earn inflation rewards
   - Yields: 3-15% annually
   - No unbonding: Locked period varies
   - Example: Ethereum staking 3.5% APR

5. Yield Farming:
   - Provide liquidity or stake
   - Earn governance tokens
   - Temporary high yields
   - Risk: Token price crashes
   - Duration: Usually 2-8 weeks

Cryptocurrency Trading:

Spot Trading:
- Buy and hold cryptocurrency
- Simple strategy
- Hodl (Hold On for Dear Life)
- Long-term wealth building

Margin Trading:
- Borrow funds to trade
- Leverage: 2x to 100x possible
- Amplified gains AND losses
- Liquidation risk if price moves against
- Advanced traders only

Day Trading:
- Buy and sell within same day
- Technical analysis
- High fees erode returns
- Stressful, time-intensive
- 90% of traders lose money

Common Trading Strategies:
- Dollar-cost averaging: Regular buys
- Buy and hold: Long-term investment
- Range trading: Buy support, sell resistance
- Trend following: Trade in direction of trend
- Arbitrage: Price differences between exchanges

Risk Management:
- Start small (1-5% of portfolio)
- Never use borrowed money if new
- Set stop losses (limit downside)
- Take profits at targets
- Avoid FOMO (Fear of Missing Out)
- Don't chase 100x coins
- Keep majority in Bitcoin/Ethereum

Red Flags:
- Guaranteed returns
- Unrealistic promises (10x overnight)
- New coins (lack history)
- Lack of developer activity
- Centralized token distribution
- Celebrity endorsements
""",
    },
    "financial_calculations": {
        "compound_interest": """
COMPOUND INTEREST - THE EIGHTH WONDER
Formula: A = P(1 + r/n)^(nt)
Where:
- A: Final amount
- P: Principal (starting amount)
- r: Annual interest rate
- n: Number of times compounded per year
- t: Number of years

Example: $10,000 at 7% for 30 years
Annual: $10,000 × (1.07)^30 = $76,123
Monthly: $10,000 × (1 + 0.07/12)^(12×30) = $81,137

Time Value of Money:
- $1,000 today > $1,000 in 10 years
- At 5% return, $1,000 grows to $1,629 in 10 years
- Starting early is crucial (exponential growth)

Age Impact (Starting $5,000/year):
- Start at 25: $1,176,000 by 65
- Start at 35: $593,000 by 65
- Start at 45: $236,000 by 65
- Difference between 25 and 35: $583,000

Rule of 72:
- Divide 72 by interest rate
- Gives years to double money
- 7% return: 72/7 = 10 years to double
- At 7% for 30 years: 3 doubling periods
- $10,000 → $20,000 → $40,000 → $80,000

Applications:
- Retirement planning: How much needed
- Savings goals: Time to reach target
- Inflation impact: Purchasing power decline
- Loan cost: Total interest paid over time
- Investment returns: Expected account growth
""",
        "loan_calculations": """
LOAN CALCULATIONS & PAYMENTS
Monthly Payment Formula:
M = P[r(1+r)^n]/[(1+r)^n-1]
Where:
- M: Monthly payment
- P: Principal (loan amount)
- r: Monthly interest rate (annual/12)
- n: Number of payments

Example: $300,000 mortgage at 6% for 30 years
- Monthly rate: 0.06/12 = 0.005
- Payments: 30 × 12 = 360
- Monthly payment: $1,799

Payment Breakdown Over Time:
- Early payments: Mostly interest
  Month 1: $1,500 interest, $299 principal
  Month 12: $1,480 interest, $319 principal
- Late payments: Mostly principal
  Month 350: $75 interest, $1,724 principal
  Month 360: $8 interest, $1,791 principal

Total Interest Paid:
30-year mortgage, $300,000, 6%:
- Total payments: $1,799 × 360 = $647,500
- Interest paid: $647,500 - $300,000 = $347,500
- Interest cost: 116% of original loan

Impact of Interest Rate:
$300,000, 30-year mortgage:
- 4%: $1,432/month, $215,500 interest
- 5%: $1,610/month, $279,500 interest
- 6%: $1,799/month, $347,500 interest
- 7%: $1,996/month, $418,600 interest
- Difference 4%-7%: $564/month, $203,100 total

Extra Payments Impact:
- Pay extra principal $200/month
- Pays off loan 5 years early
- Saves $65,000+ in interest
- Example: 25 years instead of 30

Loan Comparison:
Always compare:
- APR (true cost)
- Monthly payment
- Total interest
- Term length
- Prepayment penalties
- Closing costs
""",
        "investment_return_calculations": """
INVESTMENT RETURN CALCULATIONS
Simple Return:
Return = (Ending Value - Beginning Value) / Beginning Value
Example: Bought $1,000, now worth $1,200
Return = ($1,200 - $1,000) / $1,000 = 0.20 = 20%

Annualized Return:
Compound Annual Growth Rate (CAGR):
CAGR = (Ending Value / Beginning Value)^(1/Years) - 1
Example: $10,000 grows to $20,000 in 10 years
CAGR = ($20,000/$10,000)^(1/10) - 1 = 0.0717 = 7.17%

Dollar-Weighted Return:
Accounts for timing of deposits/withdrawals
More accurate for real-world accounts
Example: $5,000 invested in Year 1, $5,000 in Year 2
Account grows to $11,500 in Year 3
(Not the same as simple CAGR with both amounts for 3 years)

After-Tax Return:
Subtract taxes from gains
Example: 20% gain, 20% capital gains tax
After-tax return: 20% × (1 - 0.20) = 16%

Inflation-Adjusted Return:
Real return = [(1 + Nominal Return) / (1 + Inflation)] - 1
Example: 8% return, 3% inflation
Real return = [(1.08)/(1.03)] - 1 = 0.0485 = 4.85%

Benchmarking:
Compare returns against appropriate benchmark:
- Stock fund: Compare to S&P 500
- Bond fund: Compare to Bloomberg Aggregate Bond
- Balanced fund: Compare to 60/40 index
- International: Compare to MSCI World
- Crypto: Compare to Bitcoin or major index

Performance Examples (10 years):
Average annual returns:
- S&P 500: ~10% historically
- Bonds: ~4-5%
- Money market: ~3-4%
- Real estate (REITs): ~8%
- Cryptocurrencies: ~50%+ (highly volatile)

Risk-Adjusted Metrics:
Sharpe Ratio: (Return - Risk-free rate) / Standard Deviation
- Higher Sharpe = better risk-adjusted returns
- S&P 500: ~0.5-0.7 Sharpe ratio
- Quality funds: >0.7 good, >1.0 excellent
""",
    },
}

# Additional AI-friendly summaries for RAG
FINANCE_SUMMARIES = {
    "investment_guide": """
Complete guide to investing covering stocks, bonds, mutual funds, and real estate. 
Includes risk profiles, allocation strategies, and how to get started. Key metrics: P/E ratio, 
dividend yield, expense ratio. Asset allocation based on age and risk tolerance.""",
    
    "banking_guide": """
Overview of banking products including savings accounts, checking, CDs, credit cards, 
mortgages, and personal loans. Information on interest rates, fees, credit scores, 
and how to build credit responsibly.""",
    
    "tax_retirement": """
Comprehensive tax and retirement planning guide. Covers income tax brackets, deductions, 
credits, tax-advantaged accounts (401k, IRA), retirement savings strategies, and 
Social Security planning.""",
    
    "cryptocurrency": """
Introduction to cryptocurrency and blockchain technology. Covers Bitcoin, Ethereum, 
DeFi, staking, trading strategies, and risk management. Information on wallets, 
exchanges, and security considerations.""",
    
    "financial_calculations": """
Formulas and examples for compound interest, loan payments, investment returns, 
and other financial math. Rules of thumb like the Rule of 72 for quick estimations.""",
}

def get_knowledge_base():
    """Return the complete finance knowledge base"""
    return FINANCE_KNOWLEDGE_BASE

def get_knowledge_summary(category: str = None):
    """Get summaries of knowledge categories"""
    if category and category in FINANCE_SUMMARIES:
        return FINANCE_SUMMARIES[category]
    return FINANCE_SUMMARIES
