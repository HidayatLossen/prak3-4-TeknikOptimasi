from math import exp
import random


class SimulatedAnnealing:
    def __init__(
        self, varRanges, numOfInitSolution, maxIter, stoppingValue, minTemperature
    ):
        self.varRanges = varRanges
        self.numOfInitSolution = numOfInitSolution
        self.maxIter = maxIter
        self.stoppingValue = stoppingValue
        self.minTemperature = minTemperature

    # def getSolution(self, var):
    #     return var**2
    def getSolution(self, x1, x2):
        return 500 - 20 * x1 - 26 * x2 - 4 * x1 * x2 + 4 * (x1**2) + 3 * (x2**2)

    def getInitTemperature(self):
        ret = 0
        for _ in range(self.numOfInitSolution):
            solution = self.getSolution(
                random.uniform(self.varRanges["x1"][0], self.varRanges["x1"][1]),
                random.uniform(self.varRanges["x2"][0], self.varRanges["x2"][1]),
            )
            ret += solution
        return ret / self.numOfInitSolution

    def getCandidate(self, varRanges):
        u1 = random.uniform(0, 1)
        u2 = random.uniform(0, 1)
        x1 = varRanges["x1"][0] + u1 * (varRanges["x1"][1] - varRanges["x1"][0])
        x2 = varRanges["x2"][0] + u2 * (varRanges["x2"][1] - varRanges["x2"][0])
        return {"x1": x1, "x2": x2}

    def getNewVarRanges(self, candidate):
        newVarRanges = {}

        for key in candidate.keys():
            lowerBound = -6 + candidate[key]
            upperBound = 6 + candidate[key]

            if lowerBound < self.varRanges[key][0]:
                lowerBound = self.varRanges[key][0]
            if upperBound > self.varRanges[key][1]:
                upperBound = self.varRanges[key][1]

            newVarRanges[key] = [lowerBound, upperBound]
        return newVarRanges

    def mainSa(self):
        temperatur = self.getInitTemperature()
        # solutionVals = random.uniform(self.varRanges[0], self.varRanges[1])
        x1 = random.uniform(self.varRanges["x1"][0], self.varRanges["x1"][1])
        x2 = random.uniform(self.varRanges["x2"][0], self.varRanges["x2"][1])
        solution = self.getSolution(x1, x2)

        candidate = self.getCandidate(self.varRanges)
        varRanges = self.getNewVarRanges(candidate)

        i = 1
        while temperatur > self.stoppingValue:
            for _ in range(self.maxIter):
                candidate = self.getCandidate(varRanges)
                varRanges = self.getNewVarRanges(candidate)

                neighbor = self.getSolution(candidate["x1"], candidate["x2"])
                deltaE = neighbor - solution
                metropolis = exp(-deltaE / temperatur)

                if deltaE < 0 or random.uniform(0, 1) < metropolis:
                    # solution, solutionVals = neighbor, candidate
                    x1 = candidate["x1"]
                    x2 = candidate["x2"]
                    solution = neighbor

            if solution < self.stoppingValue and temperatur <= self.minTemperature:
                print(f"x1 = {x1}, x2 = {x2}, f(x1,x2) = {solution}")
                break
            else:
                temperatur = 0.8 * temperatur
                print(
                    f"{i}.  x1 = {x1} x2 = {x2}, solution : {solution} pada temperatur: {temperatur}"
                )
                i+=1
        print(
            f"\nSolusi optimum ditemukan: \nx1 = {x1}\nx2 = {x2}\nf(x1,x2) = {solution}\nTemperature = {temperatur}"
        )


varRanges = {"x1": [-2, 10], "x2": [-1, 11]}

numOfInitSolution = 4
maxIter = 5
stoppingValue = 0.005
minTemperature = 1


run = SimulatedAnnealing(
    varRanges, numOfInitSolution, maxIter, stoppingValue, minTemperature
)

run.mainSa()
