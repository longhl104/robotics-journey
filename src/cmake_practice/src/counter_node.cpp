#include <chrono>
#include <memory>
#include <string>

#include "cmake_practice/counter.hpp"
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

using namespace std::chrono_literals;

class CounterNode : public rclcpp::Node
{
public:
  CounterNode()
  : Node("counter_node")
  {
    publisher_ = this->create_publisher<std_msgs::msg::String>("/cmake_practice_chatter", 10);

    auto timer_callback = [this]() {
      auto message = std_msgs::msg::String();
      message.data = "count: " + std::to_string(counter_.next());
      RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
      publisher_->publish(message);
    };

    timer_ = this->create_wall_timer(1s, timer_callback);
  }

private:
  Counter counter_;
  rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<CounterNode>());
  rclcpp::shutdown();
  return 0;
}
