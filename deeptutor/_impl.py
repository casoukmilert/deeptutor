import sys
def main():
    a=sys.argv[1:]; topic=a[-1] if a else "general topic"
    plan=[f"Day {i}: {topic} — concept {i} + 5 practice questions" for i in range(1,8)]
    print("plan for:", topic); print("\n".join(plan))
if __name__=="__main__": main()
