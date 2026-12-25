#!/usr/bin/env python3
# Copyright (c) 2024-2026 Ziv Elovitch. All rights reserved.
# Licensed under the MIT License. See LICENSE file for details.

"""
Step 2 Simulation Test
Tests high-level design generation with real Step 1 output
"""

import asyncio
import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from workflow.step_2_high_level import Step2HighLevelDesign
from ai_agents.agent_manager import AIAgentManager
from workflow.state_manager import WorkflowStateManager

async def test_step2():
    """Test Step 2 with an example request"""

    print("=" * 80)
    print("STEP 2 SIMULATION TEST")
    print("=" * 80)

    # An example of the output of Step 1
    step1_output = {
        'devicePurpose': 'Stereo audio power amplifier for a home hi-fi system',
        'generalSpecifications': {
            'output_power': '50W per channel into 8 ohm',
            'bandwidth': '20Hz to 20kHz',
            'distortion': 'below 0.1% THD',
            'mains_input': '230V 50Hz with fuse and ground',
            'input_connector': 'RCA line-level',
            'output_connector': 'binding posts',
            'amplifier_class': 'Class AB',
            'gain_control': 'one volume knob',
            'cooling': 'passive heatsink',
            'component_preference': 'common parts, hobbyist budget'
        }
    }

    # Initialize managers
    ai_manager = AIAgentManager()

    # Initialize Step 2
    step2 = Step2HighLevelDesign(
        project_id='test-run'
    )

    # Set output paths (normally done by workflow)
    from pathlib import Path
    output_base = Path('output') / step2.project_id
    step2.output_paths = {
        'highlevel': output_base / 'highlevel',
        'lowlevel': output_base / 'lowlevel'
    }
    step2.output_paths['highlevel'].mkdir(parents=True, exist_ok=True)

    print(f"\nProject ID: {step2.project_id}")
    print(f"Output dir: {step2.output_paths['highlevel']}")

    # Run Step 2
    print("\n" + "=" * 80)
    print("Running Step 2...")
    print("=" * 80)

    try:
        result = await step2.process(
            step1_output=step1_output
        )

        print("\n" + "=" * 80)
        print("STEP 2 COMPLETED SUCCESSFULLY")
        print("=" * 80)

        # Show results
        print(f"\nModules generated: {len(result.get('modules', []))}")
        for i, module in enumerate(result.get('modules', []), 1):
            print(f"  {i}. {module.get('name', 'Unknown')}")

        print(f"\nDiagrams generated: {len(result.get('diagrams', []))}")
        for diagram in result.get('diagrams', []):
            print(f"  - {diagram.get('filename')}.png")

        print(f"\nOutput path: {step2.output_paths['highlevel']}")

        return True

    except Exception as e:
        print(f"\n❌ STEP 2 FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = asyncio.run(test_step2())
    sys.exit(0 if success else 1)
