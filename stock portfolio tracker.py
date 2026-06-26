import csv
import os
from typing import Dict
from datetime import datetime

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

class PortfolioTracker:
    """A professional-grade CLI Stock Portfolio Tracker (No Pip Needed)"""

    def __init__(self):
        # Database for stock prices
        self.market_data: Dict[str, float] = {
            "AAPL": 180.50, "TSLA": 250.20, "GOOGL": 140.75, 
            "MSFT": 400.10, "AMZN": 175.30, "META": 450.00
        }
        self.portfolio: Dict[str, int] = {}
        self.export_file = "portfolio_report.csv"

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_market(self):
        print(f"\n{Colors.HEADER}{Colors.BOLD}--- Live Market Prices ---{Colors.ENDC}")
        for ticker, price in self.market_data.items():
            print(f"{Colors.OKCYAN}{ticker:<6}{Colors.ENDC} : {Colors.OKGREEN}${price:.2f}{Colors.ENDC}")
        print("-" * 26)

    def add_position(self):
        ticker = input(f"\n{Colors.WARNING}Enter Ticker Symbol: {Colors.ENDC}").strip().upper()
        
        if ticker not in self.market_data:
            print(f"{Colors.FAIL}Error: '{ticker}' not found in current market data.{Colors.ENDC}")
            return

        try:
            shares = int(input(f"{Colors.WARNING}Enter number of shares: {Colors.ENDC}"))
            if shares <= 0:
                raise ValueError("Shares must be greater than zero.")
            
            self.portfolio[ticker] = self.portfolio.get(ticker, 0) + shares
            print(f"{Colors.OKGREEN}✓ Successfully added {shares} shares of {ticker}.{Colors.ENDC}")
        except ValueError as e:
            print(f"{Colors.FAIL}Invalid input: {e}{Colors.ENDC}")

    def generate_report(self):
        if not self.portfolio:
            print(f"\n{Colors.FAIL}Portfolio is empty. Add stocks first.{Colors.ENDC}")
            return

        total_value = 0.0
        report_data = []

        print(f"\n{Colors.HEADER}{Colors.BOLD}=== Portfolio Summary ==={Colors.ENDC}")
        print(f"{'TICKER':<8} | {'SHARES':<8} | {'PRICE':<10} | {'TOTAL VALUE'}")
        print("-" * 45)

        for ticker, shares in self.portfolio.items():
            price = self.market_data[ticker]
            position_value = price * shares
            total_value += position_value
            report_data.append([ticker, shares, price, position_value])
            
            print(f"{Colors.OKCYAN}{ticker:<8}{Colors.ENDC} | {shares:<8} | ${price:<9.2f} | {Colors.OKGREEN}${position_value:.2f}{Colors.ENDC}")

        print("-" * 45)
        print(f"{Colors.BOLD}Total Net Worth: {Colors.OKGREEN}${total_value:,.2f}{Colors.ENDC}")

        # Auto export to CSV
        try:
            with open(self.export_file, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Generated On:", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
                writer.writerow(["Ticker", "Shares", "Current Price", "Total Value"])
                writer.writerows(data for data in report_data)
                writer.writerow([])
                writer.writerow(["", "", "Total Net Worth:", total_value])
            print(f"\n{Colors.OKBLUE}📄 Excel/CSV Report successfully saved to '{self.export_file}'{Colors.ENDC}")
        except IOError as e:
            print(f"{Colors.FAIL}Error saving file: {e}{Colors.ENDC}")

    def run(self):
        self.clear_screen()
        print(f"{Colors.BOLD}{Colors.OKBLUE}Welcome to Pro Stock Portfolio Manager{Colors.ENDC}")
        
        while True:
            self.display_market()
            print(f"\n{Colors.BOLD}Options:{Colors.ENDC}")
            print("1. Add/Update Stock Position")
            print("2. Generate Report & Export")
            print("3. Exit")
            
            choice = input(f"\n{Colors.WARNING}Select an option (1-3): {Colors.ENDC}").strip()
            
            if choice == '1':
                self.add_position()
            elif choice == '2':
                self.generate_report()
            elif choice == '3':
                print(f"\n{Colors.OKBLUE}Exiting Tracker... Have a great day! 📈{Colors.ENDC}")
                break
            else:
                print(f"{Colors.FAIL}Invalid option. Please try again.{Colors.ENDC}")

if __name__ == '__main__':
    app = PortfolioTracker()
    app.run()
