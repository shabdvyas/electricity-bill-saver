"""Electricity Bill Saver - appliance cost calculator and savings planner."""
from dataclasses import dataclass

@dataclass
class Appliance:
    name: str; watts: float; hours_per_day: float; count: int=1
    def monthly_units(self,days=30):
        return self.watts/1000*self.hours_per_day*days*self.count

def bill(units,slabs=((100,4.5),(200,6.0),(400,7.5),(float("inf"),9.0))):
    """Slab-wise bill: slabs are (upper_limit_units, Rs per unit)."""
    cost=0.0; prev=0
    for limit,rate in slabs:
        taxable=min(units,limit)-prev
        if taxable>0: cost+=taxable*rate
        prev=limit
        if units<=limit: break
    return round(cost,2)

def analyze(appliances,rate_note="sample slab rates"):
    rows=sorted(((a.name,round(a.monthly_units(),1)) for a in appliances),key=lambda x:-x[1])
    total=round(sum(u for _,u in rows),1)
    return {"rows":rows,"total_units":total,"estimated_bill":bill(total),"rate_note":rate_note}

def savings_plan(appliances):
    tips=[]
    for a in appliances:
        units=a.monthly_units()
        if "ac" in a.name.lower() and a.hours_per_day>=6:
            tips.append(f"{a.name}: raise setpoint 1C and use timer - save ~{units*0.15:.0f} units/month.")
        if "geyser" in a.name.lower() or "heater" in a.name.lower():
            tips.append(f"{a.name}: heat only when needed - save ~{units*0.3:.0f} units/month.")
        if "bulb" in a.name.lower() and a.watts>9:
            tips.append(f"{a.name}: switch to 9W LED - save ~{units*0.6:.0f} units/month.")
        if "fridge" in a.name.lower():
            tips.append(f"{a.name}: keep coils clean and door sealed - save ~{units*0.1:.0f} units/month.")
    tips.append("Run washing machine with full loads; unplug standby chargers/TV.")
    return tips

def main():
    appliances=[Appliance("AC 1.5 ton",1500,8),Appliance("Fridge",150,24),Appliance("Ceiling fan",75,14,3),
                Appliance("LED bulb",9,6,6),Appliance("Geyser",2000,1),Appliance("TV",100,5),Appliance("Washing machine",500,1)]
    result=analyze(appliances)
    print("=== Electricity Bill Saver (demo) ===")
    for name,units in result["rows"]:
        bar="#"*int(units/10)
        print(f"{name:18s} {units:7.1f} units/month {bar}")
    print(f"\nTotal: {result['total_units']} units | Estimated bill: Rs {result['estimated_bill']} ({result['rate_note']})")
    print("\nSavings tips:")
    for tip in savings_plan(appliances): print(" -",tip)

if __name__=="__main__":
    main()
