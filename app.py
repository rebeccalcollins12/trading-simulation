import streamlit as st
import numpy as np
import numpy as np
import plotly.graph_objects as go
import plotly.graph_objects as go


    


if "lesson" not in st.session_state:
    st.session_state.lesson = 0

if "xp" not in st.session_state:
    st.session_state.xp = 0

if "passed_quiz" not in st.session_state:
    st.session_state.passed_quiz = False


# page configuration 
st.set_page_config(
    page_title="Trade Through Time",
    page_icon="📈",
    layout="wide"
)

from stock_data import get_stock_data
from strategies.moving_averages import moving_average_strategy
from strategies.momentum import momentum_strategy
from strategies.mean_reversion import mean_reversion_strategy
from strategies.buy_hold import buy_and_hold
from backtest import run_backtest
import pandas as pd


# creation of the side bar 
st.sidebar.title("📊 Navigation")

page = st.sidebar.radio(
    "Go to:",
    [
        "🏠 Dashboard",
        "📈 Run Simulation",
        "🎮 Experience Mode",
        "📊 Compare Results",
        "🎓 Learning Hub",
        "📓 Trading Journal",
        "⚙️ Settings"
    ]
)

#making everything a purple theme 
st.markdown("""
<style>

.main {
    background-color: #0F0A1F;
}

.big-panel {
    background: linear-gradient(
        135deg,
        #5B21B6,
        #7C3AED
    );
    padding: 50px;
    border-radius: 25px;
    text-align: center;
    color: white;
    box-shadow: 0px 8px 30px rgba(0,0,0,0.3);
}

.big-title {
    font-size: 52px;
    font-weight: bold;
}

.subtitle {
    font-size: 22px;
    color: #E9D5FF;
    margin-top: 10px;
}

.stat-card {
    background-color: #1E1B4B;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.2);
}

.stat-title {
    font-size: 18px;
    color: #C4B5FD;
}

.stat-value {
    font-size: 30px;
    font-weight: bold;
}

button[kind="primary"] {
    background-color: #7C3AED !important;
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)

#the home page that stat introduces everything 
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="big-panel">
        <div class="big-title">
        Trade Through Time
        </div>
        <div class="subtitle">
        Test strategies on historical market data and learn how traders think.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    
    col1, col2, col3 = st.columns(3)


# this is showing the available features this website offers
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">
            Strategies Available
            </div>
            <div class="stat-value">
            4
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">
            Stocks Available
            </div>
            <div class="stat-value">
            5+
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">
            Risk-Free Practice
            </div>
            <div class="stat-value">
            100%
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

# buttons for the front page 
    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        start = st.button(" Start Simulation", use_container_width=True)
        learn = st.button(" Learn First", use_container_width=True)

    if start:
        st.success("click on side bar")

    if learn:
        st.info("click on side bar ")



# the run simulation page 
# users will test differnt stratergies on the historical stock market data 
elif page == "📈 Run Simulation":

    import pandas as pd
    from datetime import date

    st.title("📈 Strategy Backtest")

    # select which stock they want 
    stocks = {
        "Microsoft (MSFT)": "MSFT",
        "Apple (AAPL)": "AAPL",
        "NVIDIA (NVDA)": "NVDA",
        "Amazon (AMZN)": "AMZN",
        "Tesla (TSLA)": "TSLA",
        "Google (GOOGL)": "GOOGL",
        "Meta (META)": "META",
        "Netflix (NFLX)": "NFLX",
        "JPMorgan Chase (JPM)": "JPM",
        "Coca-Cola (KO)": "KO",
        "Walmart (WMT)": "WMT",
        "Disney (DIS)": "DIS",
        "SPDR S&P 500 ETF (SPY)": "SPY",
        "Invesco QQQ ETF (QQQ)": "QQQ",
        "Vanguard Total Stock Market ETF (VTI)": "VTI"
        
    }

    selected_stock = st.selectbox(
        "Select Stock",
        list(stocks.keys())
    )

    ticker = stocks[selected_stock]

    # what range of stock do they want 
    start_date = st.date_input(
        "Start Date",
        value=date(2020, 1, 1)
    )

    end_date = st.date_input(
        "End Date",
        value=date(2024, 1, 1)
    )

    # Check dates
    if start_date >= end_date:
        st.error("Start date must be before end date.")
        st.stop()

    # Download stock data
    stock = get_stock_data(
        ticker,
        start_date,
        end_date
    )

    # Check the data exists
    if stock.empty:
        st.error(
            "No stock data found for this date range."
        )
        st.stop()

   
# the 4 types of stratergies 

    strategies = {
        "Buy & Hold": buy_and_hold,
        "Moving Average": moving_average_strategy,
        "Momentum": momentum_strategy,
        "Mean Reversion": mean_reversion_strategy
    }

    st.subheader("🎯 Choose Strategy Mode")

    mode = st.radio(
    "How do you want to run the simulation?",
    ["Single Strategy", "Compare All Strategies"]
    )

# this is for the single stratergy button and graph presented 
    if mode == "Single Strategy":

        selected_strategy = st.selectbox(
            "Select Strategy",
            list(strategies.keys())
        )

        if st.button("🚀 Run Strategy"):

            strategy_func = strategies[selected_strategy]
            test_stock = stock.copy()

            equity_curves = {}

            if selected_strategy == "Buy & Hold":

                final_value, profit = strategy_func(test_stock)

                equity_curve = (
                    stock["Close"] / stock["Close"].iloc[0]
                ) * 1000

                equity_curves[selected_strategy] = equity_curve

            else:

                test_stock = strategy_func(test_stock)
                results = run_backtest(test_stock)

                equity_curves[selected_strategy] = results

                final_value = results[-1]
                profit = final_value - 1000

            return_pct = (profit / 1000) * 100

            st.success(f"🏆 {selected_strategy} completed")

            col1, col2, col3 = st.columns(3)

            col1.metric("Final Value", f"£{final_value:.2f}")
            col2.metric("Profit", f"£{profit:.2f}")
            col3.metric("Return", f"{return_pct:.2f}%")

            # graph for single stratergy 
            fig = go.Figure()

            for name, curve in equity_curves.items():
                fig.add_trace(go.Scatter(
                    x=stock.index,
                    y=curve,
                    mode="lines",
                    name=name
                ))

            fig.update_layout(
                template="plotly_dark",
                title="Strategy Performance",
                xaxis_title="Date",
                yaxis_title="Portfolio Value (£)"
            )

            st.plotly_chart(fig, use_container_width=True)


# comparing all tthe stratergy button 
    else:

        if st.button("🚀 Run Comparison"):

            results_data = []
            equity_curves = {}

            for name, strategy in strategies.items():

                test_stock = stock.copy()

                if name == "Buy & Hold":

                    final_value, profit = strategy(test_stock)

                    equity_curve = (
                        stock["Close"] / stock["Close"].iloc[0]
                    ) * 1000

                    equity_curves[name] = equity_curve

                else:

                    test_stock = strategy(test_stock)
                    results = run_backtest(test_stock)

                    equity_curves[name] = results

                    final_value = results[-1]
                    profit = final_value - 1000

                return_pct = (profit / 1000) * 100

                results_data.append({
                    "Strategy": name,
                    "Final Value (£)": round(final_value, 2),
                    "Profit (£)": round(profit, 2),
                    "Return (%)": round(return_pct, 2)
                })

            df = pd.DataFrame(results_data)
            df = df.sort_values("Profit (£)", ascending=False)

            st.session_state.last_results = df

            st.subheader("🏆 Results")

            st.dataframe(df, use_container_width=True)

            # graph for the comparing stratergy 
            fig = go.Figure()

            for name, curve in equity_curves.items():
                fig.add_trace(go.Scatter(
                    x=stock.index,
                    y=curve,
                    mode="lines",
                    name=name
                ))

            fig.update_layout(
                template="plotly_dark",
                title="Strategy Comparison",
                xaxis_title="Date",
                yaxis_title="Portfolio Value (£)"
            )

            st.plotly_chart(fig, use_container_width=True)

    

            # this is the results table displaying the performance metric
            df = pd.DataFrame(results_data)

            st.session_state.last_results = df

            df = df.sort_values(
                "Profit (£)",
                ascending=False
            )

            # the top 3 stratergies from 1st - 3rd 
            st.subheader("🏆 Strategy Rankings")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    " 1st Place",
                    df.iloc[0]["Strategy"],
                    f"£{df.iloc[0]['Profit (£)']:.2f}"
                )

            with col2:
                st.metric(
                    " 2nd Place",
                    df.iloc[1]["Strategy"],
                    f"£{df.iloc[1]['Profit (£)']:.2f}"
                )

            with col3:
                st.metric(
                    " 3rd Place",
                    df.iloc[2]["Strategy"],
                    f"£{df.iloc[2]['Profit (£)']:.2f}"
                )

            st.subheader(
                " Strategy Comparison"
            )

            st.dataframe(
                df,
                width="stretch"
            )

        # the overall winning stratergy 
        best = df.iloc[0]

        st.session_state.last_stock = ticker
        st.session_state.last_profit = best["Profit (£)"]
        st.session_state.last_strategy = best["Strategy"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Best Strategy",
                best["Strategy"]
            )

        with col2:
            st.metric(
                "Final Value",
                f"£{best['Final Value (£)']:.2f}"
            )

        with col3:
            st.metric(
                "Return %",
                f"{best['Return (%)']:.2f}%"
            )



        st.success(
            f"🏆 Best Strategy: "
            f"{best['Strategy']} "
            f"with £{best['Profit (£)']:.2f} profit"
        )

            # graph - this is for a visual comparison of the portfolio growth 
        st.subheader(" Strategy Performance Comparison")
        st.write(len(stock.index))

        for strategy_name, curve in equity_curves.items():
            st.write(strategy_name, len(curve))

        fig = go.Figure()

        for strategy_name, curve in equity_curves.items():

            fig.add_trace(
                go.Scatter(
                    x=stock.index,
                    y=curve,
                    mode="lines",
                name=strategy_name
                    
                )
            )

        fig.update_layout(
            template="plotly_dark",
            title="Portfolio Growth (£1000 Starting Capital)",
            xaxis_title="Date",
            yaxis_title="Portfolio Value (£)"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )



    # re - run button to choose a differnt stock/date/stratergy 
    
        if st.button("🔁 Re-run Simulation"):
                st.rerun()


# exsperiance mode 
# this is where users can make decions for realistic sceinreios 
elif page == "🎮 Experience Mode":

    st.title("🎮 Mini Trading Experience Mode")
    st.write("Make trading decisions in real scenarios — no charts, just intuition.")

    #session state 
    if "xp" not in st.session_state:
        st.session_state.xp = 0

    if "scenario_i" not in st.session_state:
        st.session_state.scenario_i = 0

    # this is loads of questions on differnt scenerios a trader
    # could face day to day 
    #this is used to test users undertanding of strading concepts 
    scenarios = [
        {
            "title": " Strong Uptrend",
            "story": "A stock is up 10% in 3 days with strong volume.",
            "question": "What do you do?",
            "options": ["Buy", "Sell", "Wait"],
            "answer": "Buy",
            "explanation": "Momentum strategy follows strong trends upward."
        },
        {
            "title": "📉 Sharp Drop",
            "story": "A stock has dropped 8% in a week but is stable now.",
            "question": "What do you do?",
            "options": ["Buy dip", "Sell immediately", "Ignore"],
            "answer": "Buy dip",
            "explanation": "Mean reversion assumes price returns to average."
        },
        {
            "title": " Sideways Market",
            "story": "Price is moving up and down with no clear direction.",
            "question": "Which strategy struggles here?",
            "options": ["Momentum", "Mean Reversion", "Buy & Hold"],
            "answer": "Momentum",
            "explanation": "Momentum needs trends to perform well."
        },
        {
            "title": " Long-Term Growth",
            "story": "A strong company grows steadily over years.",
            "question": "Best strategy?",
            "options": ["Buy & Hold", "Momentum", "Scalping"],
            "answer": "Buy & Hold",
            "explanation": "Buy & Hold works best for long-term growth."
        },
        
        
        {
            "title": " Overextended Stock",
            "story": "A stock has risen 25% in one week and is trading far above its average price.",
            "question": "What do you do?",
            "options": ["Buy more", "Sell or take profits", "Ignore it"],
            "answer": "Sell or take profits",
            "explanation": "A mean reversion trader may expect the stock to pull back toward its average after such a rapid rise."
        },
        {
            "title": " Death Cross Signal",
            "story": "The 50-day moving average crosses below the 200-day moving average (Death Cross).",
            "question": "What do you do?",
            "options": ["Buy more", "Sell", "Ignore the signal"],
            "answer": "Sell",
            "explanation": "A Death Cross is often viewed as a bearish signal and may indicate a weakening trend."
        },
        {
            "title": " Strong Uptrend",
            "story": "A stock is up 20% in the last month, trading above its moving averages, and supported by strong volume.",
            "question": "Which strategy is MOST likely to buy?",
            "options": ["Momentum Trading", "Mean Reversion", "Buy and Hold only"],
            "answer": "Momentum Trading",
            "explanation": "Momentum traders look for strong trends and increasing buying pressure."
        },
        {
            "title": " Oversold Opportunity",
            "story": "A stock has fallen 30% in a month and is now far below its average price. There is no major negative news.",
            "question": "What do you do?",
            "options": ["Buy", "Sell", "Wait"],
            "answer": "Buy",
            "explanation": "Mean reversion traders may see this as an opportunity if they believe the price will return toward its historical average."
        },
        {
            "title": " Long-Term Investor",
            "story": "A buy and hold investor owns shares in a company for 10 years. During that time the stock experiences several corrections of 10–20%.",
            "question": "Which statement best reflects the strategy?",
            "options": [
            "Short-term volatility is expected",
            "The investor should sell during every correction",
            "Corrections mean the strategy has failed",
            "Volatility should never occur"
        ],
        "answer": "Short-term volatility is expected",
        "explanation": "Buy and hold investors understand that market corrections are normal and focus on long-term growth."
        },
        {
            "title": " Failed Breakout",
         "story": "A momentum trader buys a stock after a strong breakout. Two days later the stock falls sharply below support levels.",
         "question": "What should the trader consider?",
        "options": [
                "Risk management and stop-loss rules",
                "Ignoring the move completely",
                "Doubling down without analysis",
                "Holding forever regardless of circumstances"
            ],
            "answer": "Risk management and stop-loss rules",
         "explanation": "Momentum traders often use stop losses to protect themselves when a trend reverses unexpectedly."
        },
        {
            "title": " Bear Market Test",
            "story": "The market falls 20% during a bear market.",
            "question": "Which trader is most likely to continue holding without making major changes?",
            "options": [
                "Buy and Hold Investor",
                "Momentum Trader",
                "Scalper",
                "Day Trader"
            ],
            "answer": "Buy and Hold Investor",
         "explanation": "Buy and hold investors typically stay invested through market downturns and focus on long-term performance."
        }
]
    

    # the current sceinrio 
    i = st.session_state.scenario_i % len(scenarios)
    s = scenarios[i]

    st.subheader(s["title"])
    st.write(s["story"])

    st.write("---")

    choice = st.radio(s["question"], s["options"], key=f"choice_{i}")

    # submit the correct decision 
    if st.button("Submit Decision"):

        if choice == s["answer"]:
            st.success("✅ Correct decision!")
            st.balloons()
            st.session_state.xp += 10
        else:
            st.error("❌ Not ideal decision")

        st.info("🧠 " + s["explanation"])

        st.write(f"⭐ XP: {st.session_state.xp}")

    #next scenrio button 
    if st.button("➡️ Next Scenario"):
        st.session_state.scenario_i += 1
        st.rerun()

    st.write("---")
    st.write("💡 Tip: Try to think like a trader, not a guesser.")


# compare results 

# this shows the previous simulation results 
# and is showing the strongest performance stratergy 
# using visulisations

elif page == "📊 Compare Results":

    st.title("📊 Strategy Comparison")

    st.write("Compare how each strategy performed and understand why.")

    # checking if they just ran a comapre all stratergy simulation 
    # in the run simulation page 
    if "last_results" not in st.session_state:
        st.warning("Run a simulation first to see results here.")
        st.stop()

    df = st.session_state.last_results.copy()

    # sort out the leaderboard 
    df = df.sort_values("Profit (£)", ascending=False)

    # Leaderboard
    # ranking the stratergies from highest to lowest profit 
    st.subheader("🏆 Leaderboard")

    for i, row in df.iterrows():
        st.write(
            f"**{row['Strategy']}** → £{row['Profit (£)']:.2f} "
            f"({row['Return (%)']:.2f}%)"
        )

    st.write("---")

    # creating the bar chart for profitt compaison
    st.subheader("📊 Profit Comparison")

    chart_data = df.set_index("Strategy")["Profit (£)"]
    st.bar_chart(chart_data)

    st.write("---")

    # creating the graph for risk vs return 
    st.subheader("⚖️ Risk vs Return")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["Return (%)"],
        y=df["Profit (£)"],
        mode="markers+text",
        text=df["Strategy"],
        textposition="top center"
    ))

    fig.update_layout(
        title="Risk vs Return",
        xaxis_title="Return (%)",
        yaxis_title="Profit (£)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.write("---")

    # exsplanation of the winning sttratergy 
    best = df.iloc[0]

    st.success(
        f"🏆 Best Strategy: {best['Strategy']} "
        f"with £{best['Profit (£)']:.2f} profit"
    )

    st.info("""
Why this strategy won:

- If Momentum wins → market was trending strongly   
- If Mean Reversion wins → market was volatile / sideways   
- If Buy & Hold wins → market steadily rose   
- If Moving Average wins → trend-following worked well   
""")

    # markets insight 
    # this is a simple interpretattion of the overall market 
    avg_return = df["Return (%)"].mean()

    st.subheader("📉 Market Insight")

    if avg_return > 10:
        st.info("📈 Strong bullish market conditions")
    elif avg_return > 0:
        st.info("📊 Mildly positive market conditions")
    else:
        st.warning("📉 Weak or volatile market conditions")


# Learning Hub 
# educational content exsplaining the theory behined each 
#trading stratergy

elif page == "🎓 Learning Hub":

    st.title("🎓 Learning Hub")

    # init state 
    if "lesson" not in st.session_state:
        st.session_state.lesson = 0

    if "xp" not in st.session_state:
        st.session_state.xp = 0

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    lesson_index = st.session_state.lesson

    # Structured lessons covering investment
    # and trading concepts    
    lessons = [
        {
            "title": "📈 Lesson 1: Buy & Hold",
            "content": """
What is a Buy & Hold Strategy?

A Buy & Hold strategy is an investing approach where an investor buys an asset (such as a stock, ETF, or index fund) and keeps it for a long period of time.
Instead of trying to predict daily price movements, investors focus on the long-term growth of their investments.
Key Features

✅ Long-term investing

✅ Less focus on daily price changes

✅ Lower trading activity

✅ Potential to benefit from compound growth


The Main Principle

💡 "Time in the market is often more important than timing the market."
This means that staying invested for many years is often more effective than constantly trying to predict the perfect time to buy and sell.

Example

Imagine you buy shares of a company for £100 per share.

•	After one year, the price falls to £80.

•	After two years, it rises to £120.

•	After five years, it reaches £180.

A buy and hold investor would generally continue holding the investment through the ups and downs, believing that the investment will grow over time.


Why Do Investors Use Buy & Hold?

1️. Long-Term Growth
Historically, stock markets have generally increased in value over long periods despite temporary crashes and downturns.

2️. Less Stress
You don't need to constantly watch charts or monitor prices every day.

3️. Lower Trading Costs
Because you buy and sell less frequently:

• Fewer trading commissions may be paid.

• Investors may avoid some taxes caused by frequent trading.

4. Compound Growth

Buy and hold investors can benefit from compound growth.
Compound growth occurs when investment gains generate additional gains over time.
For example:

•	Invest £1,000

•	Earn 10% (£100)

•	New balance = £1,100

•	Another 10% gain becomes £110 instead of £100

Over many years, this effect can become very powerful.


What Are Dividends?

Some companies share part of their profits with investors through payments called dividends.
Investors can:

• Take the cash

or

• Reinvest dividends to buy more shares


What is Volatility?

Volatility refers to how much prices move up and down.

Example:

• Stock rises 15%

• Falls 10%

• Rises another 20%

These movements are normal in financial markets.


Bear Markets

A bear market is generally defined as a market decline of 20% or more from recent highs.
During a bear market:

•	Prices may fall significantly.

•	Investor confidence often decreases.

•	News headlines may become more negative.

A buy and hold investor typically continues holding investments during bear markets, believing that markets may recover over the long term.


Diversification

Diversification means spreading investments across different assets rather than putting all money into a single company or investment.
Example

Instead of buying only one stock, an investor could own:

•	Technology companies

•	Healthcare companies

•	Consumer goods companies

•	Index funds

Diversification can help reduce risk because poor performance from one investment may be balanced by stronger performance from others


Risks of Buy & Hold Investing

⚠️ Risk 1: Market Declines
Markets can experience large losses that may last months or years.

⚠️ Risk 2: Emotional Investing
Some investors panic during downturns and sell at the worst possible time.

⚠️ Risk 3: Attachment to Investments
Investors may ignore warning signs because they become emotionally attached to a company.

⚠️ Risk 4: Patience Required
Buy & Hold investing often requires years before meaningful results are seen.


Quick Summary

✅ Buy investments and hold them for the long term

✅ Focus on long-term growth rather than short-term movements

✅ Benefit from compound growth and dividends

✅ Diversification can reduce risk

✅ Volatility and bear markets are normal

✅ Patience and discipline are important

⚠️ Buy & Hold does not guarantee profits and still involves risk

Think of it like planting a tree 
You don’t dig it up every day to check it.
"""
        },
        {
    "title": "📊 Lesson 2: Moving Average Strategy",
    "content": """
What is a Moving Average Strategy?

A Moving Average Strategy is a trend-following system that uses the average price of a stock over a specific period to identify direction.

Instead of focusing on every price movement, it smooths out noise to show the overall trend.

Key Features

✅ Trend-following strategy  
✅ Uses historical price averages  
✅ Helps filter market noise  
✅ Works best in trending markets  

The Main Principle

 "The trend is your friend."

If price is above the moving average → upward trend  
If price is below the moving average → downward trend  

Example

Imagine a stock:

• 50-day moving average = £100  
• Current price = £120 → bullish trend  
• Current price = £85 → bearish trend  

A trader may:

• Buy when price crosses above the moving average  
• Sell when price crosses below it  

Golden Cross & Death Cross

📈 Golden Cross:
Short-term moving average crosses ABOVE long-term moving average → bullish signal

📉 Death Cross:
Short-term moving average crosses BELOW long-term moving average → bearish signal

Why Do Traders Use It?

1. Trend Identification  
It helps traders quickly see if the market is going up or down.

2. Reduces Noise  
Removes small random price movements.

3. Clear Signals  
Gives simple buy/sell rules.

4. Works in Strong Trends  
Very effective in trending markets.

Risks of Moving Average Strategy

⚠️ Risk 1: Lagging Indicator  
Signals happen AFTER the move starts.

⚠️ Risk 2: False Signals  
Sideways markets can cause many fake breakouts.

⚠️ Risk 3: Choppy Markets  
Frequent small losses in range-bound conditions.

Quick Summary

✅ Follows trends, doesn’t predict them  
✅ Uses price averages to reduce noise  
✅ Works best in strong trending markets  
⚠️ Can perform poorly in sideways markets  

 Think of it like surfing  
You don’t predict waves — you ride them.
"""
        },
        {
    "title": "⚡ Lesson 3: Momentum Strategy",
    "content": """
What is Momentum Trading?

Momentum trading is a strategy where traders buy assets that are already moving strongly in one direction, expecting the trend to continue.

It is based on the idea that:

 "What is strong tends to stay strong."

Key Features

✅ Trend continuation strategy  
✅ Focus on strong price movements  
✅ Uses volume and speed  
✅ Fast-paced decision making  

The Main Principle

If a stock is rising strongly → it may keep rising  
If a stock is falling strongly → it may keep falling  

Momentum traders do NOT try to buy cheap — they buy strength.

Example

• Stock rises 15% in 1 week  
• Volume increases  
• News is positive  

A momentum trader may:

👉 Buy into the trend  
👉 Ride the move upward  
👉 Exit when momentum slows  

Why Do Traders Use Momentum?

1. Profit from Trends  
Strong trends can continue longer than expected.

2. Emotional Market Behaviour  
Investors often “pile in” during strong moves.

3. Works in Bull Markets  
Especially effective when markets are rising.

4. Clear Entry Signals  
Breakouts and strong candles provide signals.

Key Tools Used

📊 RSI (Relative Strength Index)  
📊 Volume analysis  
📊 Breakout levels  
📊 Moving averages  

Risks of Momentum Trading

⚠️ Risk 1: Sudden Reversals  
Trends can collapse quickly.

⚠️ Risk 2: False Breakouts  
Price may break a level then fall back.

⚠️ Risk 3: Emotional Pressure  
Requires fast decisions and discipline.

⚠️ Risk 4: Overbuying Tops  
Buying too late in the trend can lead to losses.

Quick Summary

✅ Follows strong trends  
✅ Focuses on speed and momentum  
⚠️ High risk if trend reverses  
⚠️ Requires discipline and timing  

 Think of it like a speeding train  
You jump on while it’s moving — not after it stops.
"""
        },
        {
    "title": "🔄 Lesson 4: Mean Reversion",
    "content": """
What is Mean Reversion?

Mean reversion is the idea that prices tend to return to their long-term average over time.

When prices move too far in one direction, they often “snap back”.

Key Features

✅ Contrarian strategy  
✅ Buys weakness, sells strength  
✅ Uses averages as reference  
✅ Works best in sideways markets  

The Main Principle

💡 "What goes too far in one direction often comes back."

If price is too high → it may fall back  
If price is too low → it may rise back  

Example

• Average price = £100  
• Stock rises to £130 → overbought  
• Stock drops to £70 → oversold  

A trader may:

👉 Buy when price is too low  
👉 Sell when price is too high  

Tools Used

📊 Bollinger Bands  
📊 Moving averages  
📊 RSI (overbought/oversold levels)  

Why Do Traders Use Mean Reversion?

1. Market Correction Behaviour  
Prices rarely stay extreme forever.

2. Works in Range Markets  
Best when there is no strong trend.

3. Identifies Overreaction  
Markets often overreact to news.

4. Predictable Pullbacks  
Extremes tend to revert toward average.

Risks of Mean Reversion

⚠️ Risk 1: Strong Trends  
Prices can keep moving away from average.

⚠️ Risk 2: Catching Falling Knives  
Buying too early can lead to losses.

⚠️ Risk 3: Breaking Averages  
New trends can form and invalidate the strategy.

Quick Summary

✅ Bets on price returning to average  
✅ Best in sideways markets  
⚠️ Dangerous in strong trends  
⚠️ Requires patience and timing  

 Think of it like a rubber band  
Stretch it too far — it snaps back.
"""
        }
    ]

    lesson_index = st.session_state.lesson


    # -----------------------
    # CHECK END
    # -----------------------
    if lesson_index >= len(lessons):
        st.success("🎉 All lessons completed!")
        if st.button("Restart"):
            st.session_state.lesson = 0
            st.rerun()
        st.stop()

    lesson = lessons[lesson_index]

    st.subheader(lesson["title"])
    st.markdown(lesson["content"])

    st.write("---")

    # quiz after each lesson 
    # this is a knowlege check to unlock the next lesson
    quiz_bank = {
        0:[
    
        {
            "question": "1. What is the primary definition of a Buy & Hold strategy?",
            "options": [
                "Buying a stock and selling it the next day",
                "Purchasing an investment and holding it for the long term",
                "Trying to time the market perfectly",
                "Trading based on daily news"
            ],
            "answer": "Purchasing an investment and holding it for the long term"
        },
        {
            "question": "2. Which is a major advantage of Buy & Hold?",
            "options": [
                "Eliminates all risk",
                "Requires constant monitoring",
                "Minimizes commissions and taxes",
                "Guarantees double-digit returns"
            ],
            "answer": "Minimizes commissions and taxes"
        },
        {
            "question": "3. What is diversification?",
            "options": [
                "One stock only",
                "Risk reduction across assets",
                "Day trading",
                "Leverage trading"
            ],
            "answer": "Risk reduction across assets"
        },
        {
            "question": "4. What is volatility?",
            "options": [
                "Price movement up/down",
                "Company profit",
                "Dividends",
                "Fixed price"
            ],
            "answer": "Price movement up/down"
        },
        {
            "question": "5. Bear market is?",
            "options": [
                "20%+ drop",
                "20%+ rise",
                "No movement",
                "Only tech stocks falling"
            ],
            "answer": "20%+ drop"
        },
        {
            "question": "6. Time in market means?",
            "options": [
                "Trading daily",
                "Long-term holding",
                "Timing tops perfectly",
                "Day trading"
            ],
            "answer": "Long-term holding"
        },
        {
            "question": "7. Dividends are?",
            "options": [
                "Fees",
                "Company payouts",
                "Losses",
                "Taxes"
            ],
            "answer": "Company payouts"
        },
        {
            "question": "8. Risk of Buy & Hold?",
            "options": [
                "No risk",
                "Emotional investing",
                "Guaranteed profit",
                "No volatility"
            ],
            "answer": "Emotional investing"
        },
        {
            "question": "9. Compounding means?",
            "options": [
                "Loss growth",
                "Gains earning gains",
                "No growth",
                "Fixed returns"
            ],
            "answer": "Gains earning gains"
        },
        {
            "question": "10. Best mindset?",
            "options": [
                "Patience",
                "Panic trading",
                "Daily trading",
                "Luck"
            ],
            "answer": "Patience"
        }
    ],


    1: [
        {
            "question": "1. What is a moving average?",
            "options": [
                "Exact price prediction",
                "Average price over time",
                "Company profit",
                "Dividend tool"
            ],
            "answer": "Average price over time"
        },
        {
            "question": "2. Why use moving averages?",
            "options": [
                "Remove all risk",
                "Identify trends",
                "Guarantee profit",
                "Predict news"
            ],
            "answer": "Identify trends"
        },
        {
            "question": "3. EMA vs SMA?",
            "options": [
                "EMA reacts faster",
                "SMA reacts faster",
                "Same",
                "No difference"
            ],
            "answer": "EMA reacts faster"
        },
        {
            "question": "4. Golden cross?",
            "options": [
                "Short MA crosses above long MA",
                "Price doubles",
                "Crash signal",
                "Volume spike"
            ],
            "answer": "Short MA crosses above long MA"
        },
        {
            "question": "5. Death cross?",
            "options": [
                "Short MA crosses below long MA",
                "Price high",
                "Profit signal",
                "Dividend change"
            ],
            "answer": "Short MA crosses below long MA"
        },
        {
            "question": "6. Weakness of moving averages?",
            "options": [
                "Lagging indicator",
                "Too fast",
                "Perfect timing",
                "No data"
            ],
            "answer": "Lagging indicator"
        },
        {
            "question": "7. 200-day MA is used for?",
            "options": [
                "Long-term trend",
                "Daily trading",
                "Dividends",
                "News"
            ],
            "answer": "Long-term trend"
        },
        {
            "question": "8. False signals happen in?",
            "options": [
                "Sideways markets",
                "Strong trends",
                "Bull markets only",
                "No markets"
            ],
            "answer": "Sideways markets"
        },
        {
            "question": "9. EMA gives more weight to?",
            "options": [
                "Recent data",
                "Old data",
                "Random data",
                "No data"
            ],
            "answer": "Recent data"
        },
        {
            "question": "10. Main purpose of moving averages?",
            "options": [
                "Trend detection",
                "Luck",
                "Guessing",
                "Hype"
            ],
            "answer": "Trend detection"
        }
    ],


    2: [
        {
            "question": "1. What is momentum trading?",
            "options": [
                "Buy weak stocks",
                "Follow strong trends",
                "Hold forever",
                "Ignore charts"
            ],
            "answer": "Follow strong trends"
        },
        {
            "question": "2. Main idea of momentum?",
            "options": [
                "Trends continue",
                "Prices random",
                "Always fall",
                "No movement"
            ],
            "answer": "Trends continue"
        },
        {
            "question": "3. Best momentum stock?",
            "options": [
                "Strong uptrend",
                "Flat stock",
                "Dead stock",
                "Low volume"
            ],
            "answer": "Strong uptrend"
        },
        {
            "question": "4. Why use volume?",
            "options": [
                "Confirms trend strength",
                "Profit indicator",
                "Tax tool",
                "Dividend tool"
            ],
            "answer": "Confirms trend strength"
        },
        {
            "question": "5. Main risk?",
            "options": [
                "Trend reversal",
                "No risk",
                "Guaranteed profit",
                "No charts"
            ],
            "answer": "Trend reversal"
        },
        {
            "question": "6. Stop loss used?",
            "options": [
                "Yes",
                "No"
            ],
            "answer": "Yes"
        },
        {
            "question": "7. Best market condition?",
            "options": [
                "Trending market",
                "Flat market",
                "Closed market",
                "Random market"
            ],
            "answer": "Trending market"
        },
        {
            "question": "8. Common indicator?",
            "options": [
                "RSI",
                "GDP",
                "Weather",
                "Employees"
            ],
            "answer": "RSI"
        },
        {
            "question": "9. Why hard for beginners?",
            "options": [
                "Needs discipline and speed",
                "No risk",
                "No charts",
                "Always easy"
            ],
            "answer": "Needs discipline and speed"
        },
        {
            "question": "10. Goal of momentum?",
            "options": [
                "Ride trends",
                "Guess",
                "Random trade",
                "Hold forever"
            ],
            "answer": "Ride trends"
        }
    ],


    3: [
        {
            "question": "1. What is mean reversion?",
            "options": [
                "Price returns to average",
                "Always goes up",
                "Random move",
                "No trend"
            ],
            "answer": "Price returns to average"
        },
        {
            "question": "2. Best indicator?",
            "options": [
                "Bollinger Bands",
                "GDP",
                "Weather",
                "News"
            ],
            "answer": "Bollinger Bands"
        },
        {
            "question": "3. Oversold means?",
            "options": [
                "Too low price",
                "Too high price",
                "No price",
                "Fixed price"
            ],
            "answer": "Too low price"
        },
        {
            "question": "4. Overbought means?",
            "options": [
                "Too high price",
                "Too low price",
                "No movement",
                "Dividend"
            ],
            "answer": "Too high price"
        },
        {
            "question": "5. Risk of mean reversion?",
            "options": [
                "Strong trends",
                "No risk",
                "Guaranteed profit",
                "No volatility"
            ],
            "answer": "Strong trends"
        },
        {
            "question": "6. Best market?",
            "options": [
                "Sideways market",
                "Strong trend",
                "No market",
                "Crash only"
            ],
            "answer": "Sideways market"
        },
        {
            "question": "7. Strategy goal?",
            "options": [
                "Buy low sell average",
                "Buy high",
                "Hold forever",
                "Day trade"
            ],
            "answer": "Buy low sell average"
        },
        {
            "question": "8. Moving average used for?",
            "options": [
                "Average level",
                "Profit",
                "Tax",
                "Volume"
            ],
            "answer": "Average level"
        },
        {
            "question": "9. Advantage?",
            "options": [
                "Buy dips",
                "No risk",
                "Guaranteed win",
                "No charts"
            ],
            "answer": "Buy dips"
        },
        {
            "question": "10. Opposite of momentum?",
            "options": [
                "Yes",
                "No"
            ],
            "answer": "Yes"
        }
    ]
    
}
    
    lesson_index = st.session_state.lesson

    # submit quiz 
    if lesson_index in quiz_bank:

        st.subheader("📝 Quiz")

        questions = quiz_bank[lesson_index]
        score = 0

        for i, q in enumerate(questions):

            answer = st.radio(
                q["question"],
                q["options"],
                key=f"q_{lesson_index}_{i}"
            )

            if answer == q["answer"]:
                score += 1

    if st.button("📊 Submit Quiz"):

            percentage = (score / len(questions)) * 100

            st.subheader("Results")
            st.write(f"Score: {score}/{len(questions)}")
            st.write(f"Percentage: {percentage:.0f}%")

            if percentage >= 80: # users much achieve att least 80% before moving on 

                st.session_state.passed_quiz = True
                st.session_state.xp += 50

                st.success("🎉 Lesson Passed!")

                #  balloon coming up when succesful 
                st.balloons()

            else:
                st.error("You need at least 80% to unlock the next lesson.")

if st.session_state.passed_quiz:

        st.success("✅ Quiz Complete")

        if st.button("➡️ Next Lesson"):

            st.session_state.lesson += 1
            st.session_state.passed_quiz = False

            st.rerun()

# Trading Journal 

# this lets the users record there trades, results and personal reflection

elif page == "📓 Trading Journal":

    st.title("📓 Trading Journal")

    if "journal" not in st.session_state:
        st.session_state.journal = []

    date = st.date_input("Date")

    stock = st.text_input(
        "Stock",
        value=st.session_state.get("last_stock", "")
    )

    strategy = st.selectbox(
        "Strategy Used",
        [
            "Buy & Hold",
            "Moving Average",
            "Momentum",
            "Mean Reversion"
        ]
    )

    profit = st.number_input(
        "Profit / Loss (£)",
        value=float(
            st.session_state.get("last_profit", 0)
        )
    )

    reason = st.text_area(
        "Why did you choose this strategy?"
    )

    lesson = st.text_area(
        "What did you learn?"
    )

    if st.button("Save Journal Entry"):

        entry = {
            "Date": str(date),
            "Stock": stock,
            "Strategy": strategy,
            "Profit": profit,
            "Reason": reason,
            "Lesson": lesson
        }

        st.session_state.journal.append(entry)

        st.success("✅ Journal entry saved!")

    st.write("---")

    st.subheader("📚 Previous Entries")

    if len(st.session_state.journal) == 0:
        st.info("No journal entries yet.")

    else:

        for entry in reversed(st.session_state.journal):

            with st.expander(
                f"{entry['Date']} - {entry['Strategy']}"
            ):
                st.write(f"📈 Stock: {entry['Stock']}")
                st.write(f"💰 Profit: £{entry['Profit']}")
                st.write(f"🧠 Reason: {entry['Reason']}")
                st.write(f"📚 Lesson: {entry['Lesson']}")

    st.write("---")

    if profit > 0:
        st.success(
            "Good result. Can you explain WHY the strategy worked?"
        )
    else:
        st.warning(
            "Losses are part of trading. What could have been done differently?"
        )


# Settings 
# create a more user customerisation 

elif page == "⚙️ Settings":

    st.title("⚙️ Settings")

    # default values 
    if "starting_capital" not in st.session_state:
        st.session_state.starting_capital = 1000

    if "experience_level" not in st.session_state:
        st.session_state.experience_level = "Beginner"

    if "xp_enabled" not in st.session_state:
        st.session_state.xp_enabled = True

    if "learning_tips" not in st.session_state:
        st.session_state.learning_tips = True

    if "achievements" not in st.session_state:
        st.session_state.achievements = True

    if "goal" not in st.session_state:
        st.session_state.goal = "Learn Basics"

    # simulation seting 
    st.subheader("🎯 Simulation")

    st.session_state.starting_capital = st.number_input(
        "Starting Capital (£)",
        min_value=100,
        max_value=100000,
        value=st.session_state.starting_capital,
        step=100
    )

    st.session_state.experience_level = st.selectbox(
        "Experience Level",
        ["Beginner", "Intermediate", "Advanced"],
        index=[
            "Beginner",
            "Intermediate",
            "Advanced"
        ].index(st.session_state.experience_level)
    )

    st.write("---")

    # learning setting 
    st.subheader("🎓 Learning")

    st.session_state.xp_enabled = st.checkbox(
        "Enable XP & Progress Tracking",
        value=st.session_state.xp_enabled
    )

    st.session_state.learning_tips = st.checkbox(
        "Show Learning Tips",
        value=st.session_state.learning_tips
    )

    st.session_state.achievements = st.checkbox(
        "Enable Achievements",
        value=st.session_state.achievements
    )

    st.write("---")

    # learning goals 
    st.subheader(" Learning Goal")

    st.session_state.goal = st.selectbox(
        "What is your goal?",
        [
            "Learn Basics",
            "Understand Strategies",
            "Practice Decision Making",
            "Become Consistently Profitable"
        ],
        index=[
            "Learn Basics",
            "Understand Strategies",
            "Practice Decision Making",
            "Become Consistently Profitable"
        ].index(st.session_state.goal)
    )

    st.write(
        f"🎯 Current Goal: **{st.session_state.goal}**"
    )

    st.write("---")

    # progress 
    st.subheader(" Progress")

    st.write(
        f"⭐ XP: {st.session_state.get('xp', 0)}"
    )

    st.write(
        f"📚 Lesson: {st.session_state.get('lesson', 0) + 1}"
    )

    st.write(
        f"📝 Journal Entries: {len(st.session_state.get('journal', []))}"
    )

    st.write("---")

    # reset button 
    st.subheader("🗑 Reset Progress")

    if st.button("Reset All Progress"):

        st.session_state.lesson = 0
        st.session_state.xp = 0
        st.session_state.scenario_i = 0
        st.session_state.journal = []

        st.success("Progress reset successfully!")