from mcp.server.fastmcp import FastMCP

from services.robot_service import robot

mcp = FastMCP("Smart Robotics Lab")

# --------------------
# TOOLS
# --------------------

@mcp.tool()
def get_battery():

    """Get battery percentage"""

    return {
        "battery": robot.get_battery()
    }


@mcp.tool()
def get_temperature():

    """Get robot temperature"""

    return {
        "temperature": robot.get_temperature()
    }


@mcp.tool()
def get_camera_status():

    """Get camera status"""

    return {
        "camera_online": robot.get_camera_status()
    }


@mcp.tool()
def get_motor_speed():

    """Get motor speed"""

    return {
        "motor_speed": robot.get_motor_speed()
    }


@mcp.tool()
def get_sensor_data():

    """Get all sensor data"""

    return robot.get_sensor_data()


@mcp.tool()
def start_robot():

    """Start robot"""

    return {
        "message": robot.start_robot()
    }


@mcp.tool()
def stop_robot():

    """Stop robot"""

    return {
        "message": robot.stop_robot()
    }


@mcp.tool()
def get_robot_health():

    """Get robot health"""

    return robot.get_robot_health()


# --------------------
# RESOURCES
# --------------------

@mcp.resource("robot://logs")
def logs():

    with open(
        "resources/robot_logs.txt",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


@mcp.resource("robot://status")
def status():

    return """
Robot Status Resource

Contains robot operational status.
"""


# --------------------
# PROMPTS
# --------------------

@mcp.prompt()
def analyze_robot():

    return """
Analyze battery,
temperature,
motor speed,
camera state,
sensor data.

Generate robot health report.
"""


@mcp.prompt()
def maintenance_report():

    return """
Generate maintenance report
for robotics lab.
"""


if __name__ == "__main__":
    print("Smart Robotics Lab MCP Server Starting...")
    mcp.run()