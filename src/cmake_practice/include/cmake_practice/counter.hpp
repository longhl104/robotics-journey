#ifndef CMAKE_PRACTICE_COUNTER_HPP_
#define CMAKE_PRACTICE_COUNTER_HPP_

class Counter
{
public:
  int next();

private:
  int count_{0};
};

#endif  // CMAKE_PRACTICE_COUNTER_HPP_
