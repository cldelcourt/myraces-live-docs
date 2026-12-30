.. meta::
   :description: Stream two cameras at once with a picture-in-picture layout.

.. _picture_in_picture:

========================================================================
Picture-in-Picture Streaming
========================================================================

*Last Updated: December 24*

This feature is available to **Premium** and **Pro** subscribers.

If you're running multiple cameras, you can now combine two video inputs into a single stream — perfect for capturing both front and rear views simultaneously. The secondary camera feed is displayed as a smaller picture-in-picture window in the top-right corner of your main stream.

.. figure:: _static/images/pip/pip_example.png
    :align: center
    :width: 60%

    Picture-in-Picture example: secondary camera top right

Prerequisites
-------------

* A **Premium** or **Pro** subscription.
* A secondary streaming device (MineA5, Yi4K, or any RTMP-capable camera).
* If you are using a Custom Overlay, make sure there is **no overlay item in the top-right corner** — this space will be used by the secondary camera feed.

Configuration Steps
-------------------

1. Create a secondary camera
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Navigate to **My Cameras** and open the **BYOD Cameras** tab (or bind a second MineA5 with **"Bind New Camera"**).
* Click on **"Add RTMP Camera"**.
* Enter a name for your secondary camera (e.g., "Rear Cam") and click **"Create"**.

2. Schedule a stream event with the secondary camera
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Navigate to **My Stream Events**.
* Click on **"Schedule a Stream Event"**.
* Fill in the form as usual.
* Select your **main camera** in **"Primary Camera"**.
* Under **"Advanced Settings"**, select your secondary camera in **"Secondary Camera (Optional)"**.
* Click **"Create"**.

.. figure:: _static/images/getting_started/advanced_settings_secondary_camera.png
    :align: center
    :width: 60%

    Selecting a secondary camera under Advanced Settings

3. Start streaming from both cameras
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When the Stream Event infra status shows **"Ready"**:

* Start streaming from your **main camera** as usual, using the RTMP URL associated with that camera.
* Start streaming from your **secondary camera** using the RTMP URL associated with your secondary camera.

You can find the RTMP URL associated with each camera under the Stream Event > **"CAMERA CONFIG"** box, or on the **My Cameras** page.

.. figure:: _static/images/pip/camera_config_dual.png
    :align: center
    :width: 60%

    CAMERA CONFIG box showing RTMP URLs for both primary and secondary cameras

.. Note::
    The presence or absence of the secondary camera does not affect the stream health of the main camera. 
    If the secondary camera feed is interrupted for any reason, the main stream will continue uninterrupted.

