import argparse
import commands
def main():
    parser = argparse.ArgumentParser(description="Todo List - 命令行任务管理工具",
    formatter_class=argparse.RawTextHelpFormatter)

    subparsers = parser.add_subparsers(dest="command",help="可用命令")

    # add
    p_add = subparsers.add_parser("add",help="添加任务")
    p_add.add_argument("title",help="任务内容")

    #list
    p_list = subparsers.add_parser("list",help="查看任务")
    p_list.add_argument("--all",action="store_true",help="包含已完成任务")
    
    #done
    p_done = subparsers.add_parser("done",help="标记完成")
    p_done.add_argument("id",type=int,help="任务 ID")

    #delete
    p_del = subparsers.add_parser("delete",help="删除任务")
    p_del.add_argument("id",type=int,help="任务 ID")

    #clear
    subparsers.add_parser("clear",help="清除所有已完成任务")

    # 解析
    args = parser.parse_args()

    if args.command == "add":
        commands.add_todo(args.title)
    elif args.command == "list":
        commands.list_todos(show_all=args.all)
    elif args.command == "done":
        commands.done_todo(args.id)
    elif args.command == "delete":
        commands.delete_todo(args.id)
    elif args.command == "clear":
        commands.clear_done()
    else:parser.print_help()

if __name__ == "__main__":
    main()