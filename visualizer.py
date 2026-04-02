import time
import sys
import numpy as np
import pinocchio as pin
import meshcat
from pinocchio.visualize import MeshcatVisualizer

def start_visualizer(urdf_path, stop_event, queue):
    """
    Background process for UR5 simulation.
    Receives joint angles from the main process and updates the Meshcat view.
    """
    print(f"🎬 Starting 3D Visualizer (Meshcat)")
    
    # 1. Load the robot model
    try:
        # We use the URDF from the project
        model = pin.buildModelFromUrdf(urdf_path)
        visual_model = pin.buildModelFromUrdf(urdf_path) # Simplified: use same for viz
        
        # 2. Initialize Meshcat
        viz = MeshcatVisualizer(model, visual_model, visual_model)
        viz.initViewer(open=True)
        viz.loadViewerModel()
        
        print(f"🌍 Simulation live at: {viz.viewer.url()}")
        
        # 3. Main Update Loop
        last_q = pin.neutral(model)
        viz.display(last_q)
        
        while not stop_event.is_set():
            if not queue.empty():
                # Get the latest joint configuration
                # Format: [q1, q2, ..., qn]
                q_raw = queue.get()
                
                # Check for termination signal
                if q_raw is None:
                    break
                
                # Update visualizer
                q = np.array(q_raw)
                if len(q) == model.nq:
                    viz.display(q)
            
            time.sleep(0.01) # ~100Hz viz is plenty
            
    except Exception as e:
        print(f"❌ Visualizer Error: {e}")
    finally:
        print("🛑 Visualizer stopped.")

if __name__ == "__main__":
    # Test script for standalone visualization
    import multiprocessing
    from pathlib import Path
    
    urdf = str(Path(__file__).parent / "gello_ur5.urdf")
    stop = multiprocessing.Event()
    q = multiprocessing.Queue()
    
    p = multiprocessing.Process(target=start_visualizer, args=(urdf, stop, q))
    p.start()
    
    try:
        print("Testing visualizer... (Ctrl+C to stop)")
        while True:
            # Random movement for testing
            test_q = np.random.uniform(-1, 1, 6)
            q.put(test_q)
            time.sleep(1)
    except KeyboardInterrupt:
        stop.set()
        p.join()
