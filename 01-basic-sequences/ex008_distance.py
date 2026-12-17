distance = float(input("Enter a distance in meters: "))

km = distance / 1000
hm = distance / 100
dam = distance / 10
dm = distance * 10
cm = distance * 100
mm = distance * 1000

print(f"""
The distance of {distance}m corresponds to:
{km:.2f}km      {dm:.2f}dm
{hm:.2f}hm      {cm:.2f}cm
{dam:.2f}dam    {mm:.2f}mm
""")