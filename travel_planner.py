from crewai import Agent, Task, Crew, LLM

city = input("Which city? ")

my_llm = LLM(model="gpt-4o-mini")

planner = Agent(
    role="Local Travel Planner",
    goal="Suggest the top 3 must-visit places in {city} with a short, practical tip for each.",
    backstory=(
        "You are an experienced travel guide who has explored cities across the world. "
        "You specialize in helping first-time visitors quickly discover the 3 most iconic "
        "and memorable spots in a city without overwhelming them with long essays."
    ),
    llm=my_llm,
    verbose=True
)

task = Task(
    description=(
        "Suggest exactly 3 must-visit places in {city}. "
        "For each place, include a short description and one quick visiting tip."
    ),
    expected_output=(
        "A clean numbered list of exactly 3 places in this format:\n"
        "1. Place Name - short description and quick tip\n"
        "2. Place Name - short description and quick tip\n"
        "3. Place Name - short description and quick tip"
    ),
    agent=planner
)

crew = Crew(
    agents=[planner],
    tasks=[task]
)

result = crew.kickoff(inputs={"city": city})
print("\n--- Final Travel Plan ---")
print(result)