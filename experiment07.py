from pulp import LpMaximize, LpProblem, LpVariable, PULP_CBC_CMD

# Create an LP Maximization Problem
model = LpProblem(name="Simplex_LPP", sense=LpMaximize)

# Define Variables (x1, x2, x3 >= 0)
x1 = LpVariable(name="x1", lowBound=0)
x2 = LpVariable(name="x2", lowBound=0)
x3 = LpVariable(name="x3", lowBound=0)

# Objective Function: Maximize Z = 3x1 + 5x2 + 2x3
model += 3*x1 + 5*x2 + 2*x3, "Objective Function"

# Constraints:
model += (2*x1 + 3*x2 + 1*x3 <= 5, "Constraint 1")
model += (4*x1 + 1*x2 + 2*x3 <= 11, "Constraint 2")
model += (3*x1 + 4*x2 + 2*x3 <= 8, "Constraint 3")

# Solve using the Simplex Method
model.solve(PULP_CBC_CMD(msg=0))  # CBC Solver uses Simplex

# Display results
print(f"Optimal value of Z: {model.objective.value()}")
print(f"Optimal values of x1: {x1.value()}, x2: {x2.value()}, x3: {x3.value()}")