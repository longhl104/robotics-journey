# Reading `rclcpp` publisher and subscriber nodes

Notes from the ROS 2 Jazzy C++ member-function examples (`MinimalPublisher` / `MinimalSubscriber` in `member_function.cpp`) and from `src/cpp17_basics/src/cpp17_basics_node.cpp`. This workspace also has the lambda talker and listener in `src/cpp_pubsub/src/`.

## 1. `std::bind(&MinimalPublisher::timer_callback, this)`

In the publisher constructor, `create_wall_timer` stores this callable:

```cpp
std::bind(&MinimalPublisher::timer_callback, this)
```

`timer_callback` is a member function, so a plain function pointer is incomplete: the call also needs the object. `std::bind` packages `&MinimalPublisher::timer_callback` with `this` and returns a zero-argument callable. When the 500 ms wall timer fires, that callable runs `this->timer_callback()`, which can then use `count_` and `publisher_`.

The `cpp17_basics` node does the same job with a lambda:

```cpp
auto timer_callback = [this]() {
  // publish on /cpp17_chatter
};
```

`[this]` captures the node so the body can call `read_label()`, increment `count_`, and `publisher_->publish(message)`. The lambda *is* the callback. `std::bind` *wraps* the already-declared member `MinimalPublisher::timer_callback`. Both give `create_wall_timer` something it can invoke later with no extra arguments. `std::bind` needs `#include <functional>` and a named member; the lambda lives inline next to `create_wall_timer` and needs neither.

## 2. `std::make_shared<MinimalPublisher>()`

`main` does:

```cpp
rclcpp::spin(std::make_shared<MinimalPublisher>());
```

`std::make_shared` constructs the node on the heap and returns a `std::shared_ptr`. `rclcpp::spin` takes `rclcpp::Node::SharedPtr`, and `rclcpp::Node` inherits `std::enable_shared_from_this<Node>`, so the live node has to be owned by a shared pointer. Shared ownership keeps that object alive for `spin`, the executor, timers, and subscriptions until the last owner releases it.

A plain local `MinimalPublisher node;` is a stack object. It has no `shared_ptr` control block, `shared_from_this()` is invalid, and `spin` cannot take it. `src/cpp17_basics/src/cpp17_basics_node.cpp` uses the same pattern: `auto node = std::make_shared<Cpp17BasicsNode>();` then `rclcpp::spin(node);`.

## 3. What the publisher and subscriber `SharedPtr` members keep alive

In the publisher:

```cpp
rclcpp::Publisher<std_msgs::msg::String>::SharedPtr publisher_;
rclcpp::TimerBase::SharedPtr timer_;
```

`publisher_` owns the publisher created by `create_publisher`. `timer_` owns the wall timer. Both are class members so they outlive the constructor. While those `SharedPtr`s stay alive, the node can keep publishing and the timer can keep firing.

In the subscriber:

```cpp
rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscription_;
```

`subscription_` owns the subscription created by `create_subscription`. While it lives, the node stays subscribed to `topic` and `topic_callback` keeps receiving messages.

If `create_publisher` / `create_subscription` results were only stored in constructor locals, those entities would be destroyed when the constructor returned. `cpp17_basics` keeps the same kind of ownership in `publisher_` and `timer_`.

## 4. The `10` in `create_publisher` and `create_subscription`

```cpp
this->create_publisher<std_msgs::msg::String>("topic", 10);
this->create_subscription<std_msgs::msg::String>("topic", 10, /* callback */);
```

The integer converts to `rclcpp::QoS(10)`, which means `KeepLast(10)`: a history depth of 10 messages.

- Publisher: hold up to 10 outgoing messages when they cannot be sent immediately.
- Subscriber: hold up to 10 incoming messages; older ones are replaced once that queue is full.

`cpp17_basics` passes the same depth: `create_publisher<std_msgs::msg::String>("/cpp17_chatter", 10)`.

## 5. How the subscriber callback differs from the publisher timer callback

Publisher `timer_callback`:

```cpp
void timer_callback()
```

It takes no arguments. The timer supplies the trigger. The body builds a `std_msgs::msg::String`, writes `"Hello, world! "` plus `count_++`, logs with `RCLCPP_INFO`, and calls `publisher_->publish(message)`. It is non-`const` because it updates `count_`. Registration is `std::bind(&MinimalPublisher::timer_callback, this)`.

Subscriber `topic_callback`:

```cpp
void topic_callback(const std_msgs::msg::String & msg) const
```

It takes the arrived message. There is no timer and nothing is published. The body only logs `msg.data` with `RCLCPP_INFO`. It is `const` because it reads the message and leaves node state unchanged. Registration is `std::bind(&MinimalSubscriber::topic_callback, this, _1)`: `_1` is the placeholder for the message argument the subscription will pass in.

The same split shows up in this workspace’s lambda nodes. `publisher_lambda_function.cpp` uses `[this]() -> void` and publishes. `subscriber_lambda_function.cpp` uses `[this](std_msgs::msg::String::UniquePtr msg) -> void` and logs `msg->data`. `cpp17_basics` matches the publisher side: `[this]()` with no message argument, then publish.
