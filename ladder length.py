#pseudocode
# START
# Read a, b
# Calculate ledder_length=sqrt(a^2+b^2)
# Display ledder_length
# END

a, b=map(int,input().split())

def ladder_length(a, b):
    return (a**2+b**2)**0.5

print (f"{ladder_length(a, b):.2f}")
