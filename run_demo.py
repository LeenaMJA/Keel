#!/usr/bin/env python3
"""
Standalone demo runner for Enterprise Truth OS
Run this directly to see the before/after visualization demo
"""

import asyncio
import json
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from demo.hackathon_crm_demo import HackathonCRMDemo

async def main():
    """Run the hackathon demo"""
    print("🎯 Enterprise Truth OS - Hackathon Demo")
    print("=" * 50)
    
    try:
        demo = HackathonCRMDemo()
        
        print("🚀 Generating CRM cleaning demo...")
        demo_data = await demo.generate_hackathon_demo()
        
        print("\n📊 DEMO RESULTS:")
        print("-" * 30)
        print(f"Title: {demo_data['demo_title']}")
        print(f"Problem: {demo_data['problem_statement']}")
        print(f"Solution: {demo_data['solution_approach']}")
        
        print("\n❌ BEFORE (Chaos):")
        before = demo_data['before_data']
        print(f"- {before['total_records']} chaotic records")
        print(f"- {before['duplicate_clusters']} duplicate clusters")
        print(f"- {before['chaos_summary']['duplicate_rate']}")
        print(f"- {before['chaos_summary']['data_quality_avg']:.0%} average quality")
        
        print("\n✅ AFTER (Unified Truth):")
        after = demo_data['after_data']
        print(f"- {len(after['unified_records'])} master records")
        print(f"- {after['transformation_summary']['average_quality_score']:.0%} quality")
        print(f"- {after['transformation_summary']['processing_time']}")
        
        print("\n🎭 AGENT DEBATES:")
        for i, debate in enumerate(demo_data['agent_debates'][:2], 1):
            print(f"\nDebate {i}: {debate['field'].title()} Resolution")
            print(f"  Final Decision: {debate['final_decision']['chosen_value']}")
            print(f"  Confidence: {debate['confidence']:.0%}")
            print(f"  Messages: {len(debate['debate_messages'])} agent exchanges")
        
        print("\n💰 BUSINESS IMPACT:")
        impact = demo_data['business_impact']
        print(f"- Market: {impact['market_opportunity']['total_addressable_market']}")
        print(f"- Speed: {demo_data['transformation_metrics']['automation_metrics']['processing_speed']}")
        print(f"- Savings: {impact['enterprise_scale']['cost_savings']}")
        
        print("\n🌡️ Generating uncertainty heatmap...")
        heatmap = await demo.generate_uncertainty_heatmap()
        print(f"- {len(heatmap['records'])} records analyzed")
        print(f"- {len(heatmap['experiment_triggers'])} AI experiments proposed")
        
        print("\n🎉 Demo completed successfully!")
        print("\nTo see the full interactive demo:")
        print("1. Start the server: python main.py")
        print("2. Visit: http://localhost:8000/hackathon")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
