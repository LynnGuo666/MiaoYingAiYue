import asyncio
from app.database import engine
from app.models import Base
from app.models.user import User, UserRole
from app.models.sheet_music import SheetMusic, InstrumentRequirement
from app.models.orchestra import OrchestraMember, SkillLevel
from app.models.performance import PerformanceSession, SessionParticipant, SessionStatus
from sqlalchemy.orm import sessionmaker
from app.utils import get_password_hash

async def init_db():
    """初始化数据库"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)

    # 创建示例数据
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    try:
        # 检查是否已有管理员用户
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            print("Creating admin user...")
            admin_user = User(
                username="admin",
                email="admin@miaoying.com",
                password_hash=get_password_hash("admin123"),
                role=UserRole.ADMIN
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)

            # 创建示例乐团成员
            member = OrchestraMember(
                user_id=admin_user.id,
                instrument="Piano",
                skill_level=SkillLevel.EXPERT,
                position="Conductor"
            )
            db.add(member)

        # 创建示例乐谱
        sample_sheet = db.query(SheetMusic).filter(SheetMusic.title == "小星星").first()
        if not sample_sheet:
            print("Creating sample sheet music...")
            sample_sheet = SheetMusic(
                title="小星星",
                composer="莫扎特",
                description="经典儿童歌曲",
                tempo=120,
                key_signature="C",
                time_signature="4/4",
                difficulty=1,
                is_public=True,
                created_by=admin_user.id
            )
            db.add(sample_sheet)
            db.commit()
            db.refresh(sample_sheet)

            # 添加乐器需求
            instruments = [
                ("Piano", 1, 1, 1, False),
                ("Violin", 2, 4, 2, False),
                ("Cello", 1, 2, 2, False),
                ("Flute", 1, 2, 1, True)
            ]

            for inst_name, min_p, max_p, diff, optional in instruments:
                req = InstrumentRequirement(
                    sheet_music_id=sample_sheet.id,
                    instrument_name=inst_name,
                    min_players=min_p,
                    max_players=max_p,
                    difficulty=diff,
                    is_optional=optional
                )
                db.add(req)

        db.commit()
        print("Database initialization completed!")
        print("Admin user: admin / admin123")

    except Exception as e:
        print(f"Database initialization failed: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(init_db())