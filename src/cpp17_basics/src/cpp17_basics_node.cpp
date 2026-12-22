#include <chrono>
#include <memory>
#include <optional>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

using namespace std::chrono_literals;

class Cpp17BasicsNode : public rclcpp::Node
{
public:
  Cpp17BasicsNode()
  : Node("cpp17_basics_node"), count_(0)
  {
    this->declare_parameter("label", "");

    auto publisher = this->create_publisher<std_msgs::msg::String>("/cpp17_chatter", 10);
    publisher_ = publisher;

    auto timer_callback = [this]() {
      auto message = std_msgs::msg::String();
      std::optional<std::string> label = read_label();

      if (!label.has_value()) {
        RCLCPP_INFO(this->get_logger(), "no label was set");
        message.data = "count: " + std::to_string(count_++);
      } else {
        message.data = label.value() + ": " + std::to_string(count_++);
      }

      RCLCPP_INFO(this->get_logger(), "Publishing: '%s'", message.data.c_str());
      publisher_->publish(message);
    };

    auto timer = this->create_wall_timer(1s, timer_callback);
    timer_ = timer;
  }

private:
  std::optional<std::string> read_label() const
  {
    if (!this->has_parameter("label")) {
      return std::nullopt;
    }

    const std::string value = this->get_parameter("label").as_string();
    if (value.empty()) {
      return std::nullopt;
    }

    return value;
  }

  rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  size_t count_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<Cpp17BasicsNode>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
