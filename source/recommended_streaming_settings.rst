.. meta::
   :description: Recommended bitrate, resolution and frame rate for smooth H.264 and H.265 streams.

.. _recommended_streaming_settings:

=====================================================================
H.264 and H.265 (HEVC) Bitrate Guide
=====================================================================

*Last Updated: June 30*

How to adjust the FPS, resolution and bitrate to get a smooth stream?

* Start with these baseline settings: 720p, 30FPS, 2500 Kbps (use H.265 if your camera supports it, H.264 in hot endurance races).
* Stream is choppy? -> stop the stream, decrease the bitrate to 1500 Kbps, start the stream again.
* Stream is still choppy? -> stop the stream, decrease the resolution to 480p and the bitrate to 1200 Kbps, start the stream again.

Your stream looks great with the baseline settings but you want an even smoother stream experience?

* Stop your stream, increase the FPS to 60, increase your bitrate to 3500 Kbps, start the stream again.

H.264 (AVC) Bitrate Guide
--------------------------

.. list-table::
   :widths: 10 10 15 15
   :header-rows: 1
   :align: center

   * - Res
     - FPS
     - Min Upload Speed (Kbps)
     - Ideal Upload Speed (Kbps)
   * - 1080p
     - 60
     - 4500
     - 8000
   * - 1080p
     - 30
     - 3500
     - 6000
   * - 720p
     - 60
     - 3500
     - 6000
   * - 720p
     - 30
     - 2500
     - 4000
   * - 480p
     - 30
     - 1200
     - 2000
   * - 480p
     - 20
     - 900
     - 1500

H.265 (HEVC) Bitrate Guide
---------------------------

.. list-table::
   :widths: 10 10 15 15
   :header-rows: 1
   :align: center

   * - Res
     - FPS
     - Min Upload Speed (Kbps)
     - Ideal Upload Speed (Kbps)
   * - 1080p
     - 60
     - 3500
     - 6000
   * - 1080p
     - 30
     - 2500
     - 4000
   * - 720p
     - 60
     - 2500
     - 4000
   * - 720p
     - 30
     - 1500
     - 2500
   * - 480p
     - 30
     - 800
     - 1500
   * - 480p
     - 20
     - 600
     - 1100

