.. meta::
   :description: Design a custom stream overlay with your sponsors' logos and live race data.

.. _overlay_designer:

=============================
Overlay Customization
=============================

*Last Updated: December 24*

**Premium** and **Pro** users can design their own overlay: show your sponsors' logos, live timing and in-car data, and design around an overlay that may already be in your video.

This tutorial will walk you through how to design a custom overlay from scratch and how to use it for a stream event. You'll also learn how to update the overlay while the stream is live.

1. Uploading your logos
-----------------------

The first step is to upload any logo images you'd like to use in your custom overlay.

Go to **Overlay Designer > Logos Library** and click on "Upload a Logo" and select an image from your computer/phone. 

The image size must be under 6 MB. 

You can optimize the display of the logo in the overlay by designing or selecting a logo that will fit the best in these dimensions: **426px width and 240px height**.

2. Creating your custom overlay
-------------------------------

Next, go to the **Overlay Designer > Custom Overlays** page and click on "New Custom Overlay". Here you can choose the type of overlay items you want to display in each position and the custom color to apply.

.. figure:: _static/images/overlay_designer/designer_canvas.png
    :align: center
    :width: 90%

    Overlay Designer: click a + sign to add an item at that position

Here is a table that represents the position fields:

+---------------+---------------+---------------+
| Top Left      | Top Center    | Top Right     |
+---------------+---------------+---------------+
| Middle Left   |               | Middle Right  |
+---------------+---------------+---------------+
| Bottom Left   | Bottom Center | Bottom Right  |
+---------------+---------------+---------------+

And this table explains the different overlay item types you can choose from:

+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Overlay Item Type | Description                                                                                                           |
+===================+=======================================================================================================================+
| Nothing           | Do not display anything at this position.                                                                             |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Single Logo       | Display the selected logo.                                                                                            |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Multiple Logos    | Display the list of selected logos, rotating through the list based on the given rotation period.                     |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Driver Box        | Display the Driver Box which shows the current driver, name, team name, car number, car class, lap times, etc.        |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Gaps Box          | Display the Gaps Box which shows the gaps behind and ahead, in overall and in class.                                  |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Pits Box          | Display the Pits Box which shows the number of pits and last pit lap.                                                 |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Local Time        | Display the local time, race time and time to go.                                                                     |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Telemetry Box     | (Beta) Display live in-car data: speed, gear and RPM, temperatures, pedals. See :ref:`telemetry_overview`.            |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| Class Standings   | Display your position in class with the cars around you and the class leader.                                         |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+
| QR Code           | Display a QR code from your **QR Codes Library**.                                                                     |
+-------------------+-----------------------------------------------------------------------------------------------------------------------+

To add a new overlay item at a given position:

* Click on the + sign
* Select an overlay item type
* Click "Save Changes"

To delete an overlay item from a position:

* Click on the item
* Click on "Delete Selection"

To update an overlay item:

* Click on the item
* Click on "Edit Selection"

To resize an overlay item:

* Click on the item
* Drag and drop the handle to resize it

To move an overlay item, drag and drop it to an empty position.

Use the "Change Background" button to visualize your overlay with different in-car pictures.

To change the default stroke color of the overlay:

* Click on "Pick a Color"
* Select a new color

.. Note::
    If you plan to create a Stream Event with a resolution of 1080p to YouTube, make sure to also select **1080p** in "Select a Resolution".

When you're done, enter a **Name** and click **Save**. Changes are not kept until you click **Save**.

3. Updating your stream with a custom overlay
---------------------------------------------

Once you have created a design you're happy with, you can use it in any future or live stream events by clicking on "Update" under your event and selecting the custom overlay from the "Custom Overlay" dropdown field. 

If no custom overlay is selected, the default overlay will be used. You can update the overlay of a stream event at any time, even when the stream is live. 

If you update a custom overlay that is currently used in a live stream, it will be reflected in the live video within 20 seconds.