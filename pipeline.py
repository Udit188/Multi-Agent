from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str) -> dict:

    state = {}

    # search agent working
    print("\n"+" ="*50)
    print("1st Step - Search agent is working...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_result"] = search_result["messages"][-1].content
    print("\n Search result ", state['search_result'])

    # reader agent working
    print("\n"+" ="*50)
    print("2nd Step - Reader agent is scraping top resources...")
    print("="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages" : [("user",
            f"Based on the following search resultsabout '{topic}'"
            f"pick the most relevant URL and scraps it for deeper content.\n\n"
            f"Search Result:\n{state['search_result'][:800]}"
        )]
    })
    state["scraped_content"] = reader_result["messages"][-1].content
    print("\n Scraped content: \n", state['scraped_content'])

    # calling Writer chain
    print("\n"+" ="*50)
    print("3rd Step - Writer is drafting the report ...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS: \n {state['search_result']} \n\n"
        f"DETAILED SCRAPED CONTENT: \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })
    print("\n Final report: \n", state['report'])

    # calling critic report
    print("\n"+" ="*50)
    print("4th Step - Critic is reviewing the report ...")
    print("="*50)

    state['feedback'] = critic_chain.invoke({
        "report": state['report']
    })
    print("\n Critic report: \n", state['feedback'])

    return state


if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)