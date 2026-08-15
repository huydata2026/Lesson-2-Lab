from calculator import doanh_thu
from formatter import formatter

def main():
   revenue = doanh_thu(20, 100000000)
   print(formatter(revenue))
if __name__ == "__main__":
   main()
