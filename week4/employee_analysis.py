import pandas as pd
import matplotlib.pyplot as plt
import os


class EmployeeAnalysis:

    def __init__(self, filename):
        self.data = pd.read_csv(filename)

        os.makedirs("outputs", exist_ok=True)
        os.makedirs("charts", exist_ok=True)

    def show_data(self):
        print("\n--- Employee Data ---")
        print(self.data.head())

    def show_details(self):
        print("\n--- Dataset Details ---")
        print("Total Employees:", len(self.data))
        print("Total Columns:", len(self.data.columns))

        print("\nColumns:")
        for column in self.data.columns:
            print("-", column)

    def check_missing_values(self):
        print("\n--- Missing Values ---")
        print(self.data.isnull().sum())

    def basic_statistics(self):
        print("\n--- Basic Statistics ---")

        average_age = self.data["Age"].mean()
        average_experience = self.data["ExperienceInCurrentDomain"].mean()

        print("Average Age:", round(average_age, 2))
        print("Average Experience:", round(average_experience, 2))

    def employees_by_city(self):
        print("\n--- Employees by City ---")

        city_count = self.data["City"].value_counts()
        print(city_count)

        city_count.plot(kind="bar")

        plt.title("Employees by City")
        plt.xlabel("City")
        plt.ylabel("Number of Employees")
        plt.tight_layout()

        plt.savefig("charts/employees_by_city.png")
        plt.close()

    def employees_by_payment_tier(self):
        print("\n--- Employees by Payment Tier ---")

        payment_count = self.data["PaymentTier"].value_counts()
        print(payment_count)

        payment_count.sort_index().plot(kind="bar")

        plt.title("Employees by Payment Tier")
        plt.xlabel("Payment Tier")
        plt.ylabel("Number of Employees")
        plt.tight_layout()

        plt.savefig("charts/employees_by_payment_tier.png")
        plt.close()

    def employee_retention(self):
        print("\n--- Employee Retention ---")

        retention = self.data["LeaveOrNot"].value_counts()
        print(retention)

        retention.plot(
            kind="pie",
            autopct="%1.1f%%"
        )

        plt.title("Employee Retention")
        plt.ylabel("")
        plt.tight_layout()

        plt.savefig("charts/employee_retention.png")
        plt.close()

    def filter_by_age(self):
        print("\n--- Employee Filtering ---")

        try:
            age = int(input("Enter minimum age: "))

            result = self.data[self.data["Age"] > age]

            print("\nEmployees above", age, "years:")
            print(result)

            result.to_csv(
                "outputs/filtered_employees.csv",
                index=False
            )

            print("\nFiltered data saved successfully!")

        except ValueError:
            print("Please enter a valid number.")

    def create_summary(self):

        summary = {
            "Total Employees": [len(self.data)],
            "Average Age": [round(self.data["Age"].mean(), 2)],
            "Average Experience": [
                round(
                    self.data["ExperienceInCurrentDomain"].mean(),
                    2
                )
            ]
        }

        summary_data = pd.DataFrame(summary)

        summary_data.to_csv(
            "outputs/employee_summary.csv",
            index=False
        )

        print("\nSummary report saved successfully!")


# Main Program

employee = EmployeeAnalysis("Employee.csv")

employee.show_data()
employee.show_details()
employee.check_missing_values()
employee.basic_statistics()
employee.employees_by_city()
employee.employees_by_payment_tier()
employee.employee_retention()
employee.filter_by_age()
employee.create_summary()

print("\n===================================")
print("Employee Analysis Completed!")
print("===================================")
