import bpy
import numpy as np

T_OFFSET = 0

def add_trackers(context, clip, tracks, visibility):

        global T_OFFSET

        from . video_manager import V_WIDTH, V_HEIGHT

        scene = context.scene

        #for tracking_track in range(len(tracks[0,0])):
            #tracking_tracks.append(clip.tracking.tracks.new(name=f"track:{tracking_track}", frame=1))

        #We have Scene space (S_), Clip space (V_), Marker space (M_), and Tensor space (T_), you may claim that this is overly convoluted, and you would be right, for I am retarded

        T_OFFSET = max(scene.frame_start, clip.frame_start)

        START_FRAME = context.scene.frame_current-T_OFFSET

        M_OFFSET = T_OFFSET-clip.frame_start+1

        #-----BACKTRACK PASS-----

        supervisibility = visibility[0,START_FRAME].clone()
        oldvis = supervisibility.clone()

        for t_frame in range(START_FRAME, -1, -1):

            points = tracks[0,t_frame]
            supervisibility &= visibility[0, t_frame] #Was &=

            m_frame = t_frame+M_OFFSET
            for n, (x,y) in enumerate(points):
                if(supervisibility[n]):
                    marker = trackers[n].markers.insert_frame(m_frame)
                    marker.co = (x/V_WIDTH, 1-(y/V_HEIGHT))
                elif(oldvis[n]):
                    marker = trackers[n].markers.insert_frame(m_frame)
                    marker.mute = True
                    cos = tracks[0,t_frame,n]
                    marker.co = (cos[0]/V_WIDTH, 1-(cos[1]/V_HEIGHT))
                else:
                    trackers[n].markers.delete_frame(m_frame)

            oldvis = supervisibility.clone()

        #-----FORWARDTRACK PASS-----

        supervisibility = visibility[0,START_FRAME].clone()
        oldvis = supervisibility.clone()

        for t_frame, points in enumerate(tracks[0, START_FRAME:], start=START_FRAME): #The forward pass uses enumrate rather than range. This, as you may have guessed, is because I'm retarded
            supervisibility &= visibility[0, t_frame] #Was &=

            m_frame = t_frame+M_OFFSET

            for n, (x,y) in enumerate(points):
                if(supervisibility[n]):
                    marker = trackers[n].markers.insert_frame(m_frame)
                    marker.co = (x/V_WIDTH, 1-(y/V_HEIGHT))
                elif(oldvis[n]):
                    marker = trackers[n].markers.insert_frame(m_frame)
                    marker.mute = True
                    cos = tracks[0,t_frame,n]
                    marker.co = (cos[0]/V_WIDTH, 1-(cos[1]/V_HEIGHT))
                else:
                    trackers[n].markers.delete_frame(m_frame)

            oldvis = supervisibility.clone()


def get_trackers(context, clip):

    global T_OFFSET

    from . video_manager import V_WIDTH, V_HEIGHT

    scene = context.scene

    T_OFFSET = max(scene.frame_start, clip.frame_start)

    global trackers
    trackers = [t for t in clip.tracking.tracks if t.select]

    track_cords = []

    frame = scene.frame_current

    for t in trackers:
        marker = t.markers.find_frame(frame-clip.frame_start+1, exact=True)
        track_cords.append((frame-T_OFFSET, marker.co[0]*V_WIDTH, (1-marker.co[1])*V_HEIGHT))
    
    return track_cords
