import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the employee data
print("Loading employee data...")
df = pd.read_csv('employees.csv')

# Display basic information
print("\n" + "="*50)
print("EMPLOYEE DATA ANALYSIS REPORT")
print("="*50)

# 1. Basic Statistics
print("\n1. BASIC STATISTICS")
print("-" * 50)
print(f"Total Employees: {len(df)}")
print(f"Average Salary: ₹{df['Salary'].mean():.2f}")
print(f"Minimum Salary: ₹{df['Salary'].min()}")
print(f"Maximum Salary: ₹{df['Salary'].max()}")
print(f"Average Age: {df['Age'].mean():.1f} years")

# 2. Department-wise Analysis
print("\n2. DEPARTMENT-WISE ANALYSIS")
print("-" * 50)
dept_count = df['Department'].value_counts()
print("\nEmployee Count by Department:")
print(dept_count)

dept_salary = df.groupby('Department')['Salary'].agg(['mean', 'min', 'max'])
print("\nSalary Statistics by Department:")
print(dept_salary)

# 3. Age Analysis
print("\n3. AGE ANALYSIS")
print("-" * 50)
age_groups = pd.cut(df['Age'], bins=[20, 25, 30, 35, 40], labels=['20-25', '26-30', '31-35', '36-40'])
print("\nEmployees by Age Group:")
print(age_groups.value_counts().sort_index())

# 4. Salary Analysis
print("\n4. SALARY ANALYSIS")
print("-" * 50)
salary_ranges = pd.cut(df['Salary'], bins=[35000, 40000, 45000, 50000, 60000], 
                       labels=['35k-40k', '40k-45k', '45k-50k', '50k+'])
print("\nEmployees by Salary Range:")
print(salary_ranges.value_counts().sort_index())

# Create visualizations
print("\n5. GENERATING VISUALIZATIONS...")
print("-" * 50)

# Visualization 1: Average Salary by Department
plt.figure(figsize=(10, 6))
dept_avg_salary = df.groupby('Department')['Salary'].mean().sort_values()
dept_avg_salary.plot(kind='barh', color='skyblue', edgecolor='black')
plt.title('Average Salary by Department', fontsize=14, fontweight='bold')
plt.xlabel('Average Salary (₹)', fontsize=12)
plt.ylabel('Department', fontsize=12)
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('salary_by_department.png', dpi=300, bbox_inches='tight')
print("✓ Created: salary_by_department.png")

# Visualization 2: Employee Count by Department
plt.figure(figsize=(8, 8))
dept_count = df['Department'].value_counts()
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
plt.pie(dept_count, labels=dept_count.index, autopct='%1.1f%%', 
        startangle=90, colors=colors, wedgeprops={'edgecolor': 'black'})
plt.title('Employee Distribution by Department', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('employee_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Created: employee_distribution.png")

# Visualization 3: Age Distribution
plt.figure(figsize=(10, 6))
plt.hist(df['Age'], bins=8, color='lightgreen', edgecolor='black', alpha=0.7)
plt.title('Employee Age Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Age (years)', fontsize=12)
plt.ylabel('Number of Employees', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('age_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Created: age_distribution.png")

# Visualization 4: Salary Distribution
plt.figure(figsize=(10, 6))
plt.hist(df['Salary'], bins=10, color='coral', edgecolor='black', alpha=0.7)
plt.title('Salary Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Salary (₹)', fontsize=12)
plt.ylabel('Number of Employees', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('salary_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Created: salary_distribution.png")

# Export cleaned data
df_export = df.copy()
df_export['Salary_Range'] = salary_ranges
df_export['Age_Group'] = age_groups
df_export.to_csv('employee_analysis_results.csv', index=False)
print("✓ Created: employee_analysis_results.csv")

print("\n" + "="*50)
print("ANALYSIS COMPLETE!")
print("="*50)
print("\nGenerated Files:")
print("1. salary_by_department.png")
print("2. employee_distribution.png")
print("3. age_distribution.png")
print("4. salary_distribution.png")
print("5. employee_analysis_results.csv")
print("\nCheck your project folder for all outputs!")